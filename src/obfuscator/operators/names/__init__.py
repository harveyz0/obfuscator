import builtins
import sys
from ast import (
    AST,
    Attribute,
    Call,
    Constant,
    dump,
    Load,
    ExceptHandler,
    FunctionDef,
    Name,
    NodeTransformer,
    arg,
    parse,
    unparse,
)
from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Any, Optional, Union, Callable
from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Any, Optional, Union

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseOperator, BaseTreeWalker, visitsnames
from .namemap import Deterministic, NameMap, PyRandom, Randomizer

operator_name = __name__.replace(".", "_")


class Operations(StrEnum):
    NONE = "NONE"
    MANGLE = "MANGLE"

class RandomizerOptions(StrEnum):
    RANDOM = "RANDOM"
    DETERMINISTIC = "DETERMINISTIC"

def get_randomizer(random_option: RandomizerOptions, seed_or_level: Any, length=4) -> Randomizer:
    match random_option:
        case RandomizerOptions.RANDOM:
            return PyRandom(length=length, seed=seed_or_level)
        case RandomizerOptions.DETERMINISTIC:
            return Deterministic(length=length, level=seed_or_level)
    raise ValueError(f'Do not know what [{random_option}] is')


class RandomizerOptions(StrEnum):
    RANDOM = "RANDOM"
    DETERMINISTIC = "DETERMINISTIC"


def get_randomizer(
    random_option: RandomizerOptions, seed_or_level: Any, length=4
) -> Randomizer:
    match random_option:
        case RandomizerOptions.RANDOM:
            return PyRandom(length=length, seed=seed_or_level)
        case RandomizerOptions.DETERMINISTIC:
            return Deterministic(length=length, level=seed_or_level)
    raise ValueError(f"Do not know what [{random_option}] is")


@dataclass
class NameConfig:
    mangle_builtins: bool
    operation: Operations
    randomizer: RandomizerOptions = RandomizerOptions.DETERMINISTIC
    seed: Optional[Union[str, bytes, bytearray, int, float]] = "sha1"
    mangle_attributes: bool = True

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
    return NameConfig(False, Operations.NONE)


@register_operator(operator_name)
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
            randomizer=get_randomizer(self.__op.randomizer, self.__op.seed, length=4)
        )
        self.__namemap.add_builtins(obfuscate=self.__op.mangle_builtins)
        self.__mangle_attributes = operation.mangle_attributes

    @staticmethod
    def visitors_requested() -> tuple[str]:
        return (
            visitsnames.VISIT_NAME,
            visitsnames.VISIT_ARG,
            visitsnames.VISIT_FUNCTIONDEF,
            visitsnames.VISIT_ATTRIBUTE,
        )

    def set_visitors(self, treewalker: BaseTreeWalker, operation: Operations):
        visitors = self.visitors_requested()
        callees = dict(zip(visitors, [no_name_change] * len(visitors)))
        self.__get_name_func = lambda *args: args[0]
        match self.__op.operation:
            # case Operations.NONE:
            case Operations.MANGLE:
                callees[visitsnames.VISIT_NAME] = self.mangle_name
                callees[visitsnames.VISIT_ARG] = self.mangle_arg
                callees[visitsnames.VISIT_FUNCTIONDEF] = self.mangle_functiondef
                if self.__mangle_attributes:
                    callees[visitsnames.VISIT_ATTRIBUTE] = self.do_mangle_attributes
                self.__get_name_func = self.__namemap.get_or_add_name

        for v in self.visitors_requested():
            treewalker.setattr(v, callees[v])

    def mangle_name(self, node: NameAst, transformer: NodeTransformer) -> Any:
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

    def do_mangle_attributes(
        self, node: Attribute, transformer: NodeTransformer
    ) -> Any:
        # "Module(body=[Expr(value=Attribute(value=Attribute(value=Name(id='a', ctx=Load()), attr='b', ctx=Load()), attr='c', ctx=Load()))])"
        #new_node = transformer.generic_visit(node)
        #import pudb ; pudb.set_trace()
        obj = transformer.generic_visit(node)
        new_node = Call(
            func=Name(id=self.__namemap.get_or_add_name('getattr').obfuscation, ctx=Load()),
            args=[obj.value, Constant(value=node.attr, kind=None)], keywords=[])
        print(dump(new_node))
        return new_node

        #self.__namemap.process_attribute(node)
        #u = unparse(node)
        #obfu = self.__namemap.get_name(u)
        #p = parse(obfu.obfuscation).body[0].value
        #return p


    def no_attribute_changes(self, node: Attribute, transformer: NodeTransformer) -> Any:
        self.__namemap.process_attribute(node)
        import pudb ; pudb.set_trace()
        u = unparse(node)
        obfu = self.__namemap.get_name(u)
        p = parse(obfu.obfuscation).body[0].value
        return p

    def flatten_attribute(self, node: Attribute, transformer: NodeTransformer):
        done = False
        cur = node
        name = f'{cur.attr}'
        cur = node.value
        #import pudb ; pudb.set_trace()
        while not done:
            if isinstance(cur, Name):
                name = cur.id + '.' + name
                done = True
                break
            name = cur.attr + '.' + name
            cur = cur.value
            #if isinstance(cur.value, Attribute):
            #    name.append(cur.attr)
            #    cur = transformer.generic_visit(cur.value)
            #elif isinstance(cur.value, Name):
            #    name.append(cur.value.id)
            #    done = True
        print(name)
        return name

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
