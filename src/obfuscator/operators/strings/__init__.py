from ast import Attribute, Call, Constant, Load, Name, NodeTransformer, match_case
from base64 import b85decode, b85encode
from dataclasses import Field, field
from enum import Enum
from typing import Any

from obfuscator import BaseTreeWalker


class Operations(Enum):
    DELETE = "delete"
    NONE = "NONE"
    B85 = "b85"


def get_default() -> Field:
    return field(default=Operations.NONE)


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
            callee = delete_string
        case Operations.B85:
            callee = one_string
        case Operations.NONE:
            callee = same_string
    for v in visitors_requested():
        treewalker.setattr(v, callee)


def b85_add_import(self, *args) -> str:
    self.source = "from base64 import b85decode\n" + self.source
    return self.source


def same_string(transformer: NodeTransformer, node: Constant):
    """
    Do nothing just return the string we got.
    """
    return transformer.generic_visit(node)


def one_string(transformer: NodeTransformer, node: Constant) -> Any:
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


def delete_string(transformer: NodeTransformer, node: Constant) -> Any:
    node.value = ""
    return transformer.generic_visit(node)
