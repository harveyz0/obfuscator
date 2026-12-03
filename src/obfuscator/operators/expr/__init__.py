import logging
import sys
from ast import Constant, Expr, JoinedStr, NodeTransformer
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from ...current_registry import register_operator
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseOperator, BaseTreeWalker, visitsnames

_logger = logging.getLogger(__name__)

_operator_name = __name__.replace(".", "_")

def get_operator_name():
    return _operator_name

class Operations(StrEnum):
    NOOP = "NOOP"
    DELETE = "DELETE"


@dataclass
class ExprConfig:
    operation: Operations
    strings: bool
    integers: bool
    floats: bool


def get_operations():
    return ExprConfig


def get_default_operation() -> ExprConfig:
    return ExprConfig(Operations.NOOP, False, False, False)


def validate_operation(operation: dict | ExprConfig) -> ExprConfig:
    if isinstance(operation, ExprConfig):
        return operation
    return ExprConfig(**operation)


@register_operator(get_operator_name())
def get_operator_module():
    return sys.modules[__name__]


def register_with_treewalker(walker: BaseTreeWalker, op: ExprConfig):
    e = ExprOperator(op)
    return e.set_visitors(walker, op)


class ExprOperator(BaseOperator):
    def __init__(self, operation: ExprConfig) -> None:
        super().__init__()
        self.__op = operation

    @staticmethod
    def visitors_requested() -> tuple[str]:
        return (visitsnames.VISIT_EXPR,)

    def set_visitors(self, treewalker: BaseTreeWalker, operations: ExprConfig):
        callee = {v: noop for v in self.visitors_requested()}
        match operations.operation:
            case Operations.DELETE:
                callee = {v: self.delete for v in self.visitors_requested()}
            case NOOP:
                return

        for v in self.visitors_requested():
            treewalker.setattr(v, callee=callee[v])

    def delete(self, node: Expr, transformer: NodeTransformer):
        if not isinstance(node.value, Constant):
            #_logger.debug("WE GOT HEREEEEE!!!!!!!!!!!" + str(type(node.value)))
            return transformer.generic_visit(node)
        if self.__op.strings and isinstance(node.value.value, (JoinedStr, str)):
            return
        elif self.__op.integers and isinstance(node.value.value, int):
            raise NotImplementedError("Cannot do ints yet")
        elif self.__op.floats and isinstance(node.value.value, float):
            raise NotImplementedError("Cannot do float yet")
        return transformer.generic_visit(node)


def noop(node: Expr, transformer: NodeTransformer):
    return transformer.generic_visit(node)
