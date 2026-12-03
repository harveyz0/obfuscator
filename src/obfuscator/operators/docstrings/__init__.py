import sys
from ast import AST, Constant, Expr, NodeTransformer, get_docstring
from dataclasses import dataclass
from enum import StrEnum
from typing import Any

from ...current_registry import register_operator
from ...treewalker import BaseOperator, BaseTreeWalker, visitsnames

# FunctionDef, AsyncFunctionDef, ClassDef, or Module node

_operator_name = __name__.replace(".", "_")

def get_operator_name():
    return _operator_name


class Operations(StrEnum):
    NOOP = "NOOP"
    DELETE = "DELETE"


@dataclass
class DocStringConfig:
    operation: Operations


def get_operations():
    return DocStringConfig


def get_default_operation() -> DocStringConfig:
    return DocStringConfig(Operations.NOOP)


def validate_operation(operation):
    if isinstance(operation, DocStringConfig):
        return operation
    return get_operations()(**operation)


@register_operator(get_operator_name())
def get_operator_module():
    return sys.modules[__name__]


def register_with_treewalker(walker: BaseTreeWalker, op: DocStringConfig):
    d = DocStringOperator(op)
    d.set_visitors(walker, op)


class DocStringOperator(BaseOperator):
    def __init__(self, operation: DocStringConfig) -> None:
        super().__init__()
        self.__op = operation

    @staticmethod
    def visitors_requested() -> tuple[str]:
        return (
            visitsnames.VISIT_FUNCTIONDEF,
            visitsnames.VISIT_ASYNCFUNCTIONDEF,
            visitsnames.VISIT_CLASSDEF,
            visitsnames.VISIT_MODULE,
        )

    def set_visitors(self, treewalker: BaseTreeWalker, operation: Operations):
        fn = noop
        match self.__op.operation:
            case Operations.DELETE:
                fn = docstring_delete
            case _:
                return
        for k in self.visitors_requested():
            treewalker.setattr(k, fn)


def noop(node: AST, transformer: NodeTransformer) -> Any:
    return transformer.generic_visit(node)


def docstring_delete(node: AST, transformer: NodeTransformer) -> Any:
    # import pudb ; pudb.set_trace()
    doc = get_docstring(node, clean=False)
    if not doc:
        return noop(node, transformer)
    if isinstance(node.body[0], Expr) and isinstance(node.body[0].value, Constant):
        if node.body[0].value.value == doc:
            node.body = node.body[1:]
    return transformer.generic_visit(node)
