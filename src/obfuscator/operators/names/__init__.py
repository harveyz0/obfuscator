import logging
import builtins
import sys
from pprint import pprint
from ast import (
    AST,
    Attribute,
    Call,
    Constant,
    ExceptHandler,
    FunctionDef,
    Load,
    Name,
    Import,
    ImportFrom,
    NodeTransformer,
    alias,
    arg,
)
from dataclasses import dataclass
from enum import StrEnum
from typing import Any, Callable, Optional, Union

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...treewalker import BaseOperator, BaseTreeWalker, visitsnames
from .namemap import Deterministic, NameMap, PyRandom, Randomizer

_logger = logging.getLogger(__name__)
_operator_name = __name__.replace(".", "_")

"""
TODO Unhandled case of, import os.path
"""

def get_operator_name():
    return _operator_name

class Operations(StrEnum):
    NOOP = "NOOP"
    MANGLE = "MANGLE"


class RandomizerOptions(StrEnum):
    RANDOM = "RANDOM"
    DETERMINISTIC = "DETERMINISTIC"


def get_randomizer(
        random_option: RandomizerOptions, seed_or_level: Any, length=4, prefix="",
) -> Randomizer:
    match random_option:
        case RandomizerOptions.RANDOM:
            return PyRandom(length=length, seed_num=seed_or_level)
        case RandomizerOptions.DETERMINISTIC:
            return Deterministic(length=length, level=seed_or_level, prefix=prefix)
    raise ValueError(f"Do not know what [{random_option}] is")


@dataclass
class NameConfig:
    # mangle_builtins : Set this to true if you want the Python builtin names, the ones listed in
    #                   the builtins module, to be turned into a random name.
    mangle_builtins: bool
    # operation : Set operation to an item in the Operations enum.
    operation: Operations
    # randomizer : Set this to determine
    randomizer: RandomizerOptions = RandomizerOptions.DETERMINISTIC
    # seed : This should be set according to what you picked for randomizer.
    seed: Optional[Union[str, bytes, bytearray, int, float]] = "sha1"
    # mangle_attributes : Set this to true if you want the attributes of an object
    #                     so get pushed through the name mangler.
    mangle_attributes: bool = False
    mangle_imports: bool = False
    length: int = 4
    prefix: str = ""

    def __post_init__(self):
        if not isinstance(self.mangle_builtins, bool):
            raise ConfigError("NameConfig.do_builtins should be a boolean")
        try:
            self.operation = Operations(self.operation)
            self.randomizer = RandomizerOptions(self.randomizer)
        except ValueError as e:
            raise ConfigError(*e.args)


def get_operations():
    return NameConfig


def validate_operation(operation):
    if isinstance(operation, NameConfig):
        return operation
    return get_operations()(**operation)


def get_default_operation() -> NameConfig:
    return NameConfig(False, Operations.NOOP)


@register_operator(get_operator_name())
def get_operator_module():
    return sys.modules[__name__]


def register_with_treewalker(walker: BaseTreeWalker, op: NameConfig):
    n = NameOperator(op, op.seed)
    n.set_visitors(walker, op)


class NameOperator(BaseOperator):
    def __init__(self, operation: NameConfig, seed_a=None) -> None:
        super().__init__()
        self.__op = operation
        self.__namemap = NameMap(
            randomizer=get_randomizer(self.__op.randomizer, self.__op.seed, length=operation.length),
            obfuscate_builtins=self.__op.mangle_builtins,
        )
        # self.__namemap.add_builtins(obfuscate=self.__op.mangle_builtins)
        self.__mangle_attributes = operation.mangle_attributes
        self.__mangle_imports = operation.mangle_imports

    @staticmethod
    def visitors_requested() -> tuple[str]:
        return (
            visitsnames.VISIT_NAME,
            visitsnames.VISIT_ARG,
            visitsnames.VISIT_FUNCTIONDEF,
            visitsnames.VISIT_ATTRIBUTE,
            visitsnames.VISIT_IMPORT,
            visitsnames.VISIT_IMPORTFROM,
            visitsnames.VISIT_ALIAS,
        )

    def clear(self, walker, newVal: str):
        _logger.debug("Clearing namemap")
        self.__namemap.clear()
        return newVal

    def set_visitors(self, treewalker: BaseTreeWalker, operation: Operations):
        visitors = self.visitors_requested()
        callees = dict(zip(visitors, [no_name_change] * len(visitors)))
        self.__get_name_func = lambda *args: args[0]
        match self.__op.operation:
            case Operations.MANGLE:
                # callees[visitsnames.VISIT_ALIAS] = self.do_alias
                callees[visitsnames.VISIT_NAME] = self.mangle_name
                callees[visitsnames.VISIT_ARG] = self.mangle_arg
                callees[visitsnames.VISIT_FUNCTIONDEF] = self.mangle_functiondef
                if self.__mangle_attributes:
                    callees[visitsnames.VISIT_ATTRIBUTE] = self.visit_attributes_naive
                if self.__mangle_imports:
                    callees[visitsnames.VISIT_IMPORT] = self.do_mangle_imports
                    callees[visitsnames.VISIT_IMPORTFROM] = self.do_mangle_importfrom
                else:
                    callees[visitsnames.VISIT_IMPORT] = self.ignore_imports
                    callees[visitsnames.VISIT_IMPORTFROM] = self.ignore_importfrom

                self.__get_name_func = self.__namemap.get_or_add_name
            case Operations.NOOP:
                return

        for v in self.visitors_requested():
            treewalker.setattr(v, callees[v])
        treewalker.add_source_changed_handlers(self.clear)

    def mangle_name(self, node: Name, transformer: NodeTransformer) -> Any:
        node.id = self.__get_name_func(node.id, False).obfuscation
        return node

    def mangle_arg(self, node: arg, transformer: NodeTransformer) -> Any:
        node.arg = self.__namemap.get_or_add_name(node.arg, False).obfuscation
        return node

    def mangle_functiondef(
        self, node: FunctionDef, transformer: NodeTransformer
    ) -> Any:
        node.name = self.__namemap.get_or_add_name(node.name, False).obfuscation
        return transformer.generic_visit(node)

    def current_get_name_function(self) -> Callable:
        return self.__get_name_func

    def old_do_mangle_attributes(
        self, node: Attribute, transformer: NodeTransformer
    ) -> Any:
        # "Module(body=[Expr(value=Attribute(value=Attribute(value=Name(id='a', ctx=Load()), attr='b', ctx=Load()), attr='c', ctx=Load()))])"
        # new_node = transformer.generic_visit(node)
        from ast import dump
        from sys import exit
        #print(dump(node, indent=2))
        obj = transformer.generic_visit(node)
        #print(dump(node, indent=2))
        #exit(1)
        new_node = Call(
            func=Name(
                id=self.__namemap.get_or_add_name("getattr").obfuscation, ctx=Load()
            ),
            args=[obj.value, Constant(value=node.attr, kind=None)],
            keywords=[],
            col_offset=node.col_offset,
            end_col_offset=node.end_col_offset,
            end_lineno=node.end_lineno,
            lineno=node.lineno)
        return new_node


    def visit_attributes_naive(self, node: Attribute, transformer: NodeTransformer) -> Any:
        return Attribute(value=transformer.visit(node.value),
                         attr=self.__namemap.get_or_add_name(node.attr).obfuscation,
                         ctx=node.ctx,
                         lineno=node.lineno,
                         col_offset=node.col_offset,
                         end_col_offset=node.end_col_offset,
                         end_lineno=node.end_lineno)

    def do_mangle_attributes(self, node: Attribute, transformer: NodeTransformer) -> Any:
        # from ast import unparse, dump
        # print(dump(node, indent=2))
        # print(unparse(node))
        # from sys import exit ; exit(1)
        from ast import iter_fields
        def depth_visit(dnode, transformer):
            for field, old_value in iter_fields(dnode):
                if isinstance(old_value, list):
                    pass





        return Attribute(value=transformer.generic_visit(node.value), attr=self.__namemap.get_or_add_name(node.attr).obfuscation, ctx=node.ctx)



    # {{{ mangle everything
    def mangle_alias_list(self, names: list[alias], transformer: NodeTransformer) -> list[alias]:
        return [self.mangle_alias(n, transformer) for n in names]

    def do_mangle_imports(self, node: Import, transformer: NodeTransformer) -> Any:
        return Import(names=self.mangle_alias_list(node.names, transformer), lineno=node.lineno, col_offset=node.col_offset, end_col_offset=node.end_col_offset, end_lineno=node.end_lineno)

    def do_mangle_importfrom(self, node: ImportFrom, transformer: NodeTransformer) -> Any:
        mod = node.module
        if node.module is not None:
            mod = self.__namemap.get_or_add_name(node.module).obfuscation
        return transformer.generic_visit(ImportFrom(module=mod,
                                                    names=self.mangle_alias_list(node.names, transformer),
                                                    col_offset=node.col_offset,
                                                    end_col_offset=node.end_col_offset,
                                                    end_lineno=node.end_lineno,
                                                    level=node.level,
                                                    lineno=node.lineno))

    def mangle_alias(self, node: alias, transformer: NodeTransformer) -> Any:
        _logger.error("ALIASSSS")
        return alias(name=self.__namemap.get_or_add_name(node.name).obfuscation,
                     asname=self.__namemap.get_or_add_name(node.asname).obfuscation if node.asname is not None else None,
                                                    col_offset=node.col_offset,
                                                    end_col_offset=node.end_col_offset,
                                                    end_lineno=node.end_lineno,
                                                    lineno=node.lineno)
    # }}}


    # {{{ Ignore imports but mangle as names
    def ignore_imports(self, node: Import, transformer: NodeTransformer) -> Any:
        return Import(names=self.ignore_alias_list(node.names, transformer), lineno=node.lineno, col_offset=node.col_offset, end_col_offset=node.end_col_offset, end_lineno=node.end_lineno)

    def ignore_importfrom(self, node: ImportFrom, transformer: NodeTransformer) -> Any:
        mod = node.module
        if node.module is not None:
            mod = self.__namemap.get_or_add_name(node.module, obfuscate=False).obfuscation
        return transformer.generic_visit(ImportFrom(module=mod,
                                                    names=self.ignore_alias_list(node.names, transformer),
                                                    col_offset=node.col_offset,
                                                    end_col_offset=node.end_col_offset,
                                                    end_lineno=node.end_lineno,
                                                    level=node.level,
                                                    lineno=node.lineno))

    def ignore_alias_list(self, names: list[alias], transformer: NodeTransformer) -> list[alias]:
        return [self.ignore_alias(n, transformer) for n in names]

    def ignore_alias(self, node: alias, transformer: NodeTransformer) -> alias:
        return alias(name=self.__namemap.get_or_add_name(node.name, obfuscate=False).obfuscation,
                     asname=self.__namemap.get_or_add_name(node.asname, obfuscate=True).obfuscation if node.asname is not None else None,
                                                    col_offset=node.col_offset,
                                                    end_col_offset=node.end_col_offset,
                                                    end_lineno=node.end_lineno,
                                                    lineno=node.lineno)
    # }}}

        # return transformer.generic_visit(node)

        # self.__namemap.process_attribute(node)
        # u = unparse(node)
        # obfu = self.__namemap.get_name(u)
        # p = parse(obfu.obfuscation).body[0].value
        # return p


#    def no_attribute_changes(self, node: Attribute, transformer: NodeTransformer) -> Any:
#        self.__namemap.process_attribute(node)
#        import pudb ; pudb.set_trace()
#        u = unparse(node)
#        obfu = self.__namemap.get_name(u)
#        p = parse(obfu.obfuscation).body[0].value
#        return p
#
#    def flatten_attribute(self, node: Attribute, transformer: NodeTransformer):
#        done = False
#        cur = node
#        name = f'{cur.attr}'
#        cur = node.value
#        #import pudb ; pudb.set_trace()
#        while not done:
#            if isinstance(cur, Name):
#                name = cur.id + '.' + name
#                done = True
#                break
#            name = cur.attr + '.' + name
#            cur = cur.value
#            #if isinstance(cur.value, Attribute):
#            #    name.append(cur.attr)
#            #    cur = transformer.generic_visit(cur.value)
#            #elif isinstance(cur.value, Name):
#            #    name.append(cur.value.id)
#            #    done = True
#        print(name)
#        return name


def no_name_change(node: AST, transformer: NodeTransformer) -> Any:
    return transformer.generic_visit(node)


def zero_ExcetHandler(transformer: NodeTransformer, node: ExceptHandler) -> Any:
    return transformer.generic_visit(node)


def mangle_name(node: AST, transformer: NodeTransformer) -> Any:
    if hasattr(node, "name") and not hasattr(node, "id"):  # an ExceptHandler node
        node.name = "wich"
    elif hasattr(node, "id"):
        node.id = "sand"
    return node


"""
def toeplitz_multiplication(u, c, r=None):
    n = len(u)
    if r is None:
        r = c
    u1 = zeros((2*n))
    u1[0:n] = u

    c = np.concatenate((c, [0], r[-1:0:-1]))

    y1 = circulant_multiplication(u1, c)

    return y1[0:n]
"""
