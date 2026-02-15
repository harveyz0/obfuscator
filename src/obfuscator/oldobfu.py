import builtins
from ast import (
    AST,
    AnnAssign,
    Assign,
    AsyncFunctionDef,
    Attribute,
    AugAssign,
    Call,
    ClassDef,
    Constant,
    ExceptHandler,
    Expr,
    FunctionDef,
    Global,
    Import,
    ImportFrom,
    JoinedStr,
    Load,
    Module,
    Name,
    NodeTransformer,
    Store,
)
from ast import Tuple as TupleAst
from ast import alias, arg, parse, unparse
from base64 import b85decode, b85encode
from collections import UserDict
from dataclasses import dataclass, field
from logging import DEBUG, ERROR, basicConfig, debug, info
from random import choice, choices, randint
from re import finditer, sub
from string import ascii_letters, digits
from sys import argv
from typing import Dict, Iterable, List, Tuple

from obfuscator.names import mangle_name

from .namemap import NameMap


class Obfuscator(NodeTransformer):
    def __init__(self, source="", level=0):
        super().__init__()
        self.source = source
        if 0 == level:
            self.level_zero()
        else:
            raise ValueError(f"Do not know level {level}")
        self._namemap = NameMap()

    @property
    def namemap(self) -> NameMap:
        return self._namemap

    def level_zero(self):
        from .names import mangle_name
        from .strings import delete_string

        self.visit_String = lambda node: delete_string(self, node)
        self.visit_ExceptHandler = lambda node: mangle_name(self, node)
        # self.visit_Constant = lambda node: print("got to the lambda")
        # self.visit_Name = lambda node: mangle_name(self, node)

    def generic_visit(self, node: AST) -> AST:
        return super().generic_visit(mangle_name(self, node))

    def parse(self) -> AST:
        return parse(self.source)

    # def visit_Name(self, node) -> Any:
    #    return self._visit_Name(self, node)

    # def visit_ExceptHandler(self, node: ExceptHandler) -> Any:
    #    return self._visit_ExceptHandler(self, node)

    def visit_Constant(self, node: Constant) -> Any:
        if isinstance(node.value, str):
            return self.visit_String(self, node)
        return super().generic_visit(node)

    @property
    def source(self) -> str:
        return self.__source

    @source.setter
    def source(self, newVal: str):
        self.__source = newVal

    def obfuscate(self) -> str:
        ast = self.parse()
        ast = self.visit(ast)
        return unparse(ast)

    def __getattribute__(self, name: str, /) -> Any:
        # print(f"Looking for {name}")
        return super().__getattribute__(name)

    def visit_Module(self, node: AST):
        return super().generic_visit(node)

    def visit_FunctionDef(self, node: AST):
        # (identifier name, arguments args,
        # stmt* body, expr* decorator_list, expr? returns,
        # string? type_comment, type_param* type_params)
        return super().generic_visit(node)

    def visit_AsyncFunctionDef(self, node: AST):
        # (identifier name, arguments args,
        # stmt* body, expr* decorator_list, expr? returns,
        # string? type_comment, type_param* type_params)
        return super().generic_visit(node)

    def visit_ClassDef(self, node: AST):
        # (identifier name,
        #    expr* bases,
        #    keyword* keywords,
        #    stmt* body,
        #    expr* decorator_list,
        #    type_param* type_params)
        return super().generic_visit(node)

    def visit_Return(self, node: AST):
        return super().generic_visit(node)

    def visit_Delete(self, node: AST):
        return super().generic_visit(node)

    def visit_Assign(self, node: AST):
        return super().generic_visit(node)

    def visit_TypeAlias(self, node: AST):
        return super().generic_visit(node)

    def visit_AugAssign(self, node: AST):
        return super().generic_visit(node)

    def visit_AnnAssign(self, node: AST):
        return super().generic_visit(node)

    def visit_For(self, node: AST):
        return super().generic_visit(node)

    def visit_AsyncFor(self, node: AST):
        return super().generic_visit(node)

    def visit_While(self, node: AST):
        return super().generic_visit(node)

    def visit_If(self, node: AST):
        return super().generic_visit(node)

    def visit_With(self, node: AST):
        return super().generic_visit(node)

    def visit_AsyncWith(self, node: AST):
        return super().generic_visit(node)

    def visit_Match(self, node: AST):
        return super().generic_visit(node)

    def visit_Raise(self, node: AST):
        return super().generic_visit(node)

    def visit_Try(self, node: AST):
        return super().generic_visit(node)

    def visit_TryStar(self, node: AST):
        return super().generic_visit(node)

    def visit_Assert(self, node: AST):
        return super().generic_visit(node)

    def visit_Import(self, node: AST):
        return super().generic_visit(node)

    def visit_ImportFrom(self, node: AST):
        # (identifier? module, alias* names, int? level)
        return super().generic_visit(node)

    def visit_Global(self, node: AST):
        # (identifier* names)
        return super().generic_visit(node)

    def visit_Nonlocal(self, node: AST):
        # (identifier* names)
        return super().generic_visit(node)

    def visit_Expr(self, node: AST):
        return super().generic_visit(node)

    def visit_Pass(self, node: AST):
        return super().generic_visit(node)

    def visit_Break(self, node: AST):
        return super().generic_visit(node)

    def visit_Continue(self, node: AST):
        return super().generic_visit(node)

    def visit_expr(self, node: AST):
        return super().generic_visit(node)

    def visit_BoolOp(self, node: AST):
        return super().generic_visit(node)

    def visit_NamedExpr(self, node: AST):
        return super().generic_visit(node)

    def visit_BinOp(self, node: AST):
        return super().generic_visit(node)

    def visit_UnaryOp(self, node: AST):
        return super().generic_visit(node)

    def visit_Lambda(self, node: AST):
        return super().generic_visit(node)

    def visit_IfExp(self, node: AST):
        return super().generic_visit(node)

    def visit_Dict(self, node: AST):
        return super().generic_visit(node)

    def visit_Set(self, node: AST):
        return super().generic_visit(node)

    def visit_ListComp(self, node: AST):
        return super().generic_visit(node)

    def visit_SetComp(self, node: AST):
        return super().generic_visit(node)

    def visit_DictComp(self, node: AST):
        return super().generic_visit(node)

    def visit_GeneratorExp(self, node: AST):
        return super().generic_visit(node)

    def visit_Await(self, node: AST):
        return super().generic_visit(node)

    def visit_Yield(self, node: AST):
        return super().generic_visit(node)

    def visit_YieldFrom(self, node: AST):
        return super().generic_visit(node)

    def visit_Compare(self, node: AST):
        return super().generic_visit(node)

    def visit_Call(self, node: AST):
        return super().generic_visit(node)

    def visit_FormattedValue(self, node: AST):
        return super().generic_visit(node)

    def visit_Interpolation(self, node: AST):
        return super().generic_visit(node)

    def visit_JoinedStr(self, node: AST):
        return super().generic_visit(node)

    def visit_TemplateStr(self, node: AST):
        return super().generic_visit(node)

    def visit_Constant(self, node: AST):
        print("GOT TO THE BARE ONE")
        return super().generic_visit(node)

    def visit_Attribute(self, node: AST):
        return super().generic_visit(node)

    def visit_Subscript(self, node: AST):
        return super().generic_visit(node)

    def visit_Starred(self, node: AST):
        return super().generic_visit(node)

    def visit_Name(self, node: AST):
        # (identifier id, expr_context ctx)
        return super().generic_visit(node)

    def visit_List(self, node: AST):
        return super().generic_visit(node)

    def visit_Tuple(self, node: AST):
        return super().generic_visit(node)

    def visit_Slice(self, node: AST):
        return super().generic_visit(node)

    def visit_expr_context(self, node: AST):
        return super().generic_visit(node)

    def visit_Load(self, node: AST):
        return super().generic_visit(node)

    def visit_Store(self, node: AST):
        return super().generic_visit(node)

    def visit_Del(self, node: AST):
        return super().generic_visit(node)

    def visit_boolop(self, node: AST):
        return super().generic_visit(node)

    def visit_And(self, node: AST):
        return super().generic_visit(node)

    def visit_Or(self, node: AST):
        return super().generic_visit(node)

    def visit_operator(self, node: AST):
        return super().generic_visit(node)

    def visit_Add(self, node: AST):
        return super().generic_visit(node)

    def visit_Sub(self, node: AST):
        return super().generic_visit(node)

    def visit_Mult(self, node: AST):
        return super().generic_visit(node)

    def visit_MatMult(self, node: AST):
        return super().generic_visit(node)

    def visit_Div(self, node: AST):
        return super().generic_visit(node)

    def visit_Mod(self, node: AST):
        return super().generic_visit(node)

    def visit_Pow(self, node: AST):
        return super().generic_visit(node)

    def visit_LShift(self, node: AST):
        return super().generic_visit(node)

    def visit_RShift(self, node: AST):
        return super().generic_visit(node)

    def visit_BitOr(self, node: AST):
        return super().generic_visit(node)

    def visit_BitXor(self, node: AST):
        return super().generic_visit(node)

    def visit_BitAnd(self, node: AST):
        return super().generic_visit(node)

    def visit_FloorDiv(self, node: AST):
        return super().generic_visit(node)

    def visit_unaryop(self, node: AST):
        return super().generic_visit(node)

    def visit_Invert(self, node: AST):
        return super().generic_visit(node)

    def visit_Not(self, node: AST):
        return super().generic_visit(node)

    def visit_UAdd(self, node: AST):
        return super().generic_visit(node)

    def visit_USub(self, node: AST):
        return super().generic_visit(node)

    def visit_cmpop(self, node: AST):
        return super().generic_visit(node)

    def visit_Eq(self, node: AST):
        return super().generic_visit(node)

    def visit_NotEq(self, node: AST):
        return super().generic_visit(node)

    def visit_Lt(self, node: AST):
        return super().generic_visit(node)

    def visit_LtE(self, node: AST):
        return super().generic_visit(node)

    def visit_Gt(self, node: AST):
        return super().generic_visit(node)

    def visit_GtE(self, node: AST):
        return super().generic_visit(node)

    def visit_Is(self, node: AST):
        return super().generic_visit(node)

    def visit_IsNot(self, node: AST):
        return super().generic_visit(node)

    def visit_In(self, node: AST):
        return super().generic_visit(node)

    def visit_NotIn(self, node: AST):
        return super().generic_visit(node)

    def visit_comprehension(self, node: AST):
        return super().generic_visit(node)

    def visit_excepthandler(self, node: AST):
        return super().generic_visit(node)

    def visit_ExceptHandler(self, node: AST):
        return super().generic_visit(node)

    def visit_arguments(self, node: AST):
        return super().generic_visit(node)

    def visit_arg(self, node: AST):
        # (identifier arg, expr? annotation, string? type_comment)
        #  attributes (int lineno, int col_offset, int? end_lineno, int? end_col_offset)
        return super().generic_visit(node)

    def visit_keyword(self, node: AST):
        return super().generic_visit(node)

    def visit_alias(self, node: AST):
        # (identifier name, identifier? asname)
        # attributes (int lineno, int col_offset, int? end_lineno, int? end_col_offset)
        return super().generic_visit(node)

    def visit_withitem(self, node: AST):
        return super().generic_visit(node)

    def visit_match_case(self, node: AST):
        return super().generic_visit(node)

    def visit_pattern(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchValue(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchSingleton(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchSequence(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchMapping(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchClass(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchStar(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchAs(self, node: AST):
        return super().generic_visit(node)

    def visit_MatchOr(self, node: AST):
        return super().generic_visit(node)

    def visit_type_ignore(self, node: AST):
        return super().generic_visit(node)

    def visit_TypeIgnore(self, node: AST):
        return super().generic_visit(node)

    def visit_type_param(self, node: AST):
        return super().generic_visit(node)

    def visit_TypeVar(self, node: AST):
        return super().generic_visit(node)

    def visit_ParamSpec(self, node: AST):
        return super().generic_visit(node)

    def visit_TypeVarTuple(self, node: AST):
        return super().generic_visit(node)

    def visit_slice(self, node: AST):
        return super().generic_visit(node)

    def visit_Index(self, node: AST):
        return super().generic_visit(node)

    def visit_ExtSlice(self, node: AST):
        return super().generic_visit(node)

    def visit_Suite(self, node: AST):
        return super().generic_visit(node)

    def visit_AugLoad(self, node: AST):
        return super().generic_visit(node)

    def visit_AugStore(self, node: AST):
        return super().generic_visit(node)

    def visit_Param(self, node: AST):
        return super().generic_visit(node)
