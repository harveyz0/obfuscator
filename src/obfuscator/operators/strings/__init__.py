import logging
import sys
from ast import (
    AST,
    Attribute,
    Add,
    BinOp,
    Call,
    Constant,
    Expr,
    FormattedValue,
    JoinedStr,
    Load,
    Name,
    NodeTransformer,
    #TemplateStr,
    dump,
    match_case,
)
from base64 import b85decode, b85encode
from enum import Enum, StrEnum
from typing import Any

from ...current_registry import register_operator
from ...opregistry import ConfigError
from ...opregistry import validate_operation as super_validate_operation
from ...treewalker import BaseTreeWalker, visitsnames


_logger = logging.getLogger(__name__)
_operator_name = __name__.replace(".", "_")

def get_operator_name():
    return _operator_name


class Operations(StrEnum):
    DELETE = "DELETE"
    NOOP = "NOOP"
    B85 = "B85"
    HEX = "HEX"


def get_operations() -> Enum:
    return Operations


def get_default_operation() -> Operations:
    return Operations.NOOP


def validate_operation(operation: str) -> Operations:
    return super_validate_operation(operation, Operations)


@register_operator(get_operator_name())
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
        #visitsnames.VISIT_TEMPLATESTR,
        visitsnames.VISIT_FORMATTEDVALUE,
        #visitsnames.VISIT_EXPR,
    )


def set_visitors(treewalker: BaseTreeWalker, operations: Operations):
    # Default to Operations.NOOP so we just return the same node we got
    # callee = {v: same_string for v in visitors_requested()}
    # BUG : We have to bomb out if we see a template string. As our obfuscations
    # will become part of the template changing the resulting program.
    #callee[visitsnames.VISIT_TEMPLATESTR] = visit_TemplateStr_fail
    callee = {}
    match operations:
        case Operations.DELETE:
            callee = {v: delete_str for v in visitors_requested()}
            #callee[visitsnames.VISIT_EXPR] = visit_Expr_delete
            _logger.debug(f"{__name__} operation is delete_string {operations}")
        case Operations.B85:
            _logger.debug(f"{__name__} operation is one_string {operations}")
            callee[visitsnames.VISIT_STRING] = one_string
            callee[visitsnames.VISIT_JOINEDSTR] = visit_b85_joined_str
        case Operations.HEX:
            callee[visitsnames.VISIT_STRING] = visit_String_hex
            callee[visitsnames.VISIT_JOINEDSTR] = visit_Joinedstr_hex
            callee[visitsnames.VISIT_FORMATTEDVALUE] = visit_FormattedValue_hex
    for v in visitors_requested():
        try:
            treewalker.setattr(v, callee=callee[v])
        except KeyError:
            pass

"""
def visit_TemplateStr_fail(node: TemplateStr, transformer: NodeTransformer):
    raise NotImplementedError("Can not turn template strings into hex encoded bytes")
"""

def visit_String_hex(node: Constant, transformer: NodeTransformer):
    # TODO Should get the name of the fromhex from namemap as it may be obfuscated
    return JoinedStr(values=[FormattedValue(value=Call(
        func=Attribute(
            value=Call(
                func=Attribute(
                    value=transformer.generic_visit(Name(id="bytes", ctx=Load())), attr="fromhex", ctx=Load()
                ),
                args=[Constant(value=bytes(node.value.encode()).hex())],
                keywords=[],
            ),
            attr="decode",
            ctx=Load(),
        ),
        args=[],
        keywords=[]),
        conversion=-1,
        format_spec=None,
    )])


def visit_FormattedValue_hex(node: FormattedValue, transformer: NodeTransformer):
    return transformer.generic_visit(node)

def visit_Joinedstr_hex(node: JoinedStr, transformer: NodeTransformer):
    """

    TODO : I don't think we need the BinOp
    """
    def process_operand(n: AST):
        if isinstance(n, FormattedValue):
            return JoinedStr(values=[n])
        return n
    def do_loop(rest):
        if len(rest) > 1:
            return BinOp(
                left=do_loop(rest[:-1]),
                op=Add(),
                right=process_operand(rest[-1]))
        else:
            return process_operand(rest[0])
    if 2 > len(node.values):
        return transformer.generic_visit(node)
    return transformer.generic_visit(do_loop(node.values))




def visit_Expr_delete(node: Expr, transformer: NodeTransformer):
    if not isinstance(node.value, Constant):
        return transformer.generic_visit(node)
    if isinstance(node.value.value, str):
        return
    return node

def delete_str(node: AST, transformer: NodeTransformer):
    return Constant(value="")


"""
def obfu_template_str(node: TemplateStr, transformer: BaseTreeWalker):
    # print(node)
    return node
"""

def delete_formated_str(node: FormattedValue, transformer: BaseTreeWalker):
    _logger.debug(f"delete_formated_str {dump(node)}")
    return FormattedValue(
        value=transformer.generic_visit(node.value),
        conversion=node.conversion,
        format_spec=(
            node.format_spec
            if node.format_spec is None
            else transformer.generic_visit(node.format_spec)
        ),
    )


def delete_joined_str(node: JoinedStr, transformer: BaseTreeWalker):
    _logger.debug(f"delete_joined_str {dump(node)}")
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


def visit_b85_joined_str(node: JoinedStr, transformer: NodeTransformer) -> Any:
    values = []
    append = values.append # Saves us a getattr every time
    for v in node.values:
        visited = transformer.generic_visit(v)
        append(v if isinstance(visited, FormattedValue) else FormattedValue(value=visited, conversion=-1, format_spec=None))
    return JoinedStr(values=values)

def one_string(node: Constant, transformer: NodeTransformer) -> Any:
    """
    Encode all strings into base 85. This would require us to add the import to the top of the
        source tree.
    """
    _logger.debug(f"Setting value {node} {node.value} to the b85encode")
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
