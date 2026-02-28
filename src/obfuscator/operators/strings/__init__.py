import logging
import sys
from ast import (
    Attribute,
    Call,
    Constant,
    FormattedValue,
    JoinedStr,
    Load,
    Name,
    NodeTransformer,
    TemplateStr,
    match_case,
)
from base64 import b85decode, b85encode
from enum import Enum, StrEnum
from typing import Any

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseTreeWalker, visitsnames

operator_name = __name__.replace(".", "_")

logger = logging.getLogger(__name__)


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
    return (
        visitsnames.VISIT_STRING,
        visitsnames.VISIT_JOINEDSTR,
        visitsnames.VISIT_TEMPLATESTR,
        visitsnames.VISIT_FORMATTEDVALUE,
    )


def set_visitors(treewalker: BaseTreeWalker, operations: Operations):
    callee = {v: same_string for v in visitors_requested()}
    callee[visitsnames.VISIT_TEMPLATESTR] = obfu_template_str
    match operations:
        case Operations.DELETE:
            logger.debug(f"{__name__} operation is delete_string {operations}")
            callee[visitsnames.VISIT_STRING] = delete_string
            callee[visitsnames.VISIT_JOINEDSTR] = delete_joined_str
            callee[visitsnames.VISIT_TEMPLATESTR] = delete_formated_str
        case Operations.B85:
            logger.debug(f"{__name__} operation is one_string {operations}")
            callee[visitsnames.VISIT_STRING] = one_string
        # case Operations.NONE:
        #    logger.debug(f"{__name__} operation is same_string {operations}")
        #    callee[visitsnames.VISIT_STRING] = same_string
    for v in visitors_requested():
        treewalker.setattr(v, callee=callee[v])


def obfu_template_str(node: TemplateStr, transformer: BaseTreeWalker):
    # print(node)
    return node


def delete_formated_str(node: FormattedValue, transformer: BaseTreeWalker):
    return FormattedValue(
        value=transformer.visit(node.value),
        conversion=node.conversion,
        format_spec=node.format_spec,
    )


def delete_joined_str(node: JoinedStr, transformer: BaseTreeWalker):
    # JoinedStr(values=[Constant(value='do this other foo '), FormattedValue(value=Call(func=Name(id='foo', ctx=Load()), args=[Name(id='a', ctx=Load())]), conversion=-1, format_spec=JoinedStr(values=[Constant(value='.2f')]))])
    # I could probably replace this with a call into generic_visit passing the node
    return JoinedStr(values=[transformer.visit(v) for v in node.values])


def b85_add_import(self, *args) -> str:
    return "from base64 import b85decode\n" + self.source


def same_string(node: Constant, transformer: NodeTransformer):
    """
    We are not gonna change the string itself but we have to call generic_visit otherwise names and
    IDs won't get hit when we're in a JoinedStr or FormattedStr.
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
