from ast import AST, NodeTransformer, parse

from . import BaseTreeWalker
from .namemap import NameMap


class TreeWalker(BaseTreeWalker):
    def __init__(self) -> None:
        super().__init__()
        self._namemap = NameMap()
        self.__source = ""
        self.source_changed_handlers = []

    def modifiers(self):
        pass

    @property
    def namemap(self) -> NameMap:
        return self._namemap
