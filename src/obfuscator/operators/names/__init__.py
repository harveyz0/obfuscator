import sys
from ast import AST, ExceptHandler, NodeTransformer
from dataclasses import Field, field
from enum import Enum
from typing import Any

from obfuscator import BaseOperator, BaseTreeWalker
from obfuscator.opregistry.registry import register_operator

from .namemap import NameMap


class Operations(Enum):
    NONE = "NONE"
    MANGLE = "MANGLE"


def get_default_dataclass() -> type | Field:
    return str, field(default=Operations.MANGLE)


@register_operator(__name__.replace(".", "_"))
def get_operator_module():
    return sys.modules[__name__]


def register_with_treewalker(walker: BaseTreeWalker, op: Operations):
    n = NameOperator(op)
    n.set_visitors(walker, op)


class NameOperator(BaseOperator):
    def __init__(self, operation: Operations) -> None:
        super().__init__()
        self.__op = operation
        self.__namemap = NameMap()

    @staticmethod
    def visitors_requested() -> tuple[str]:
        return ("visit_Name",)

    def set_visitors(self, treewalker: BaseTreeWalker, operation: Operations):
        callee = no_name_change
        match self.__op:
            # case Operations.NONE:
            case Operations.MANGLE:
                callee = self.mangle_name

        for v in self.visitors_requested():
            treewalker.setattr(v, callee)
            # setattr(treewalker, v, callee)

    def mangle_name(self, node: AST, transformer: NodeTransformer) -> Any:
        print("Inside the instance")
        return node


def no_name_change(node: AST, transformer: NodeTransformer) -> Any:
    print("CHANINGINGINN NAMEEESSSS")
    return transformer.generic_visit(node)


def zero_ExcetHandler(transformer: NodeTransformer, node: ExceptHandler) -> Any:
    return transformer.generic_visit(node)


def mangle_name(node: AST, transformer: NodeTransformer) -> Any:
    if hasattr(node, "name") and not hasattr(node, "id"):  # an ExceptHandler node
        node.name = "wich"
    elif hasattr(node, "id"):
        node.id = "sand"
    return node


def mangle_name(node, attr_name="name"):
    # TODO : change the name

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
