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
from dataclasses import dataclass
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
        # self.visit_Name = lambda node: mangle_name(self, node)

    def generic_visit(self, node: AST) -> AST:
        return super().generic_visit(mangle_name(self, node))

    def parse(self) -> AST:
        return parse(self.source)

    # def visit_Name(self, node) -> Any:
    #    return self._visit_Name(self, node)

    def visit_ExceptHandler(self, node: ExceptHandler) -> Any:
        return self._visit_ExceptHandler(self, node)

    def visit_Constant(self, node: Constant) -> Any:
        if isinstance(node.value, str):
            return self._visit_String(self, node)
        return super().generic_visit(node)

    @property
    def source(self) -> str:
        return self.__source

    @source.setter
    def source(self, newVal: str):
        self.__source = newVal

    def obfuscate(self) -> str:
        # import pudb

        # pudb.set_trace()
        ast = self.parse()
        ast = self.visit(ast)
        return unparse(ast)

    def __getattribute__(self, name: str, /) -> Any:
        # print(f"Looking for {name}")
        return super().__getattribute__(name)


def visit_String(astcode: Constant):
    pass
