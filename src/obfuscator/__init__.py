from ast import AST, NodeTransformer, parse, unparse
from enum import Enum


class BaseTreeWalker(NodeTransformer):
    def __init__(self) -> None:
        super().__init__()
        self.__source = ""
        self.source_changed_handlers = []

    def parse(self) -> AST:
        return parse(self.source)

    @property
    def source(self) -> str:
        return self.__source

    @source.setter
    def source(self, newVal: str):
        self.__source = newVal
        for h in self.source_changed_handlers:
            h(self, newVal)

    def add_source_changed_handlers(self, *handlers):
        for h in handlers:
            if not callable(h):
                raise ValueError(f"Handler {h} is not a callable object")
            self.source_changed_handlers.append(h)

    def setattr(self, name, callee):
        print(f"setattr {name} to {callee}")
        if not callable(callee):
            raise ValueError(
                f"Callee is expected to be a callable object but got {callee}"
            )
        self.__setattr__(name, callee)

    def register_operator(self, operator, operation: Enum):
        operator.set_visitors(self, operation)

    def obfuscate(self) -> str:
        ast = self.parse()
        ast = self.visit(ast)
        return unparse(ast)

    def __getattribute__(self, name: str, /):
        # print(f"LOOKING FOR {name}")
        return super().__getattribute__(name)


class BaseOperator:
    pass
