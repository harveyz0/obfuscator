import builtins
import sys
from ast import AST, ExceptHandler, FunctionDef, Name, NodeTransformer, arg
from dataclasses import dataclass
from enum import Enum, StrEnum
from typing import Any, Optional, Union

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseOperator, BaseTreeWalker, visitsnames
from .namemap import NameMap

operator_name = __name__.replace(".", "_")


class Operations(StrEnum):
    NONE = "NONE"
    MANGLE = "MANGLE"


@dataclass
class NameConfig:
    mangle_builtins: bool
    operation: Operations
    seed: Optional[Union[str, bytes, bytearray, int, float]] = None

    def __post_init__(self):
        if not isinstance(self.mangle_builtins, bool):
            raise ConfigError("NameConfig.do_builtins should be a boolean")
        try:
            self.operation = Operations(self.operation)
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
        self.__namemap = NameMap(seed_a=seed_a)
        self.__namemap.add_builtins(obfuscate=self.__op.mangle_builtins)


    @staticmethod
    def visitors_requested() -> tuple[str]:
        return (visitsnames.VISIT_NAME, visitsnames.VISIT_ARG, visitsnames.VISIT_FUNCTIONDEF)

    def set_visitors(self, treewalker: BaseTreeWalker, operation: Operations):
        visitors = self.visitors_requested()
        callees = dict(zip(visitors, [no_name_change] * len(visitors)))
        match self.__op.operation:
            # case Operations.NONE:
            case Operations.MANGLE:
                callees[visitsnames.VISIT_NAME] = self.mangle_name
                callees[visitsnames.VISIT_ARG] = self.mangle_arg
                callees[visitsnames.VISIT_FUNCTIONDEF] = self.mangle_functiondef

        for v in self.visitors_requested():
            treewalker.setattr(v, callees[v])

    def mangle_name(self, node: NameAst, transformer: NodeTransformer) -> Any:
        node.id = self.__namemap.get_or_add_name(node.id, False).obfuscation
        return node

    def mangle_arg(self, node: arg, transformer: NodeTransformer) -> Any:
        node.arg = self.__namemap.get_or_add_name(node.arg, False).obfuscation
        return node

    def mangle_functiondef(self, node: FunctionDef, transformer: NodeTransformer) -> Any:
        node.name = self.__namemap.get_or_add_name(node.name, False).obfuscation
        return transformer.generic_visit(node)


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
