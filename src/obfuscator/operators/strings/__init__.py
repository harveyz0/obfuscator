import sys
from ast import Attribute, Call, Constant, Load, Name, NodeTransformer, match_case
from base64 import b85decode, b85encode
from enum import Enum, StrEnum
from typing import Any

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseTreeWalker

operator_name = __name__.replace(".", "_")


class Operations(StrEnum):
    DELETE = "delete"
    NONE = "NONE"
    B85 = "b85"


def get_operations() -> Enum:
    return Operations


def get_default_operation() -> Operations:
    return Operations.NONE


def validate_operation(operation: str) -> Operations:
    return super_validate_operation(operation, Operations)


@register_operator(operator_name)
def get_operator_module():
    return sys.modules[__name__]


def register_with_treewalker(walker: BaseTreeWalker, op: Operations):
    if Operations.B85 == op:
        walker.add_source_changed_handlers(b85_add_import)
    set_visitors(walker, op)


def visitors_requested() -> tuple[str]:
    return ("visit_String",)


def set_visitors(treewalker: BaseTreeWalker, operations: Operations):
    callee = same_string
    match operations:
        case Operations.DELETE:
            print("DELLTINGINIGN")
            callee = delete_string
        case Operations.B85:
            print("B85 SHIT")
            callee = one_string
        case Operations.NONE:
            print("NOTHING")
            callee = same_string
    for v in visitors_requested():
        treewalker.setattr(v, callee)


def b85_add_import(self, *args) -> str:
    return "from base64 import b85decode\n" + self.source


def same_string(node: Constant, transformer: NodeTransformer):
    """
    Do nothing just return the string we got.
    """
    return transformer.generic_visit(node)


def one_string(node: Constant, transformer: NodeTransformer) -> Any:
    """
    Encode all strings into base 85. This would require us to add the import to the top of the
        source tree.
    """
    encoded = b85encode(node.value.encode())
    return Call(
        func=Attribute(
            value=Call(
                func=Name(id="b85decode", ctx=Load()),
                args=[Constant(value=encoded)],
                keywords=[],
            ),
            attr="decode",
            ctx=Load(),
        ),
        args=[],
        keywords=[],
    )


def delete_string(node: Constant, transformer: NodeTransformer) -> Any:
    node.value = ""
    return transformer.generic_visit(node)
