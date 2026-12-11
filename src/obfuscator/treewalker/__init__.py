import logging
from ast import AST, NodeTransformer, parse, unparse, dump
from enum import Enum
from typing import Any

from .exceptions import TreeWalkerError

_logger = logging.getLogger(__name__)


class BaseTreeWalker(NodeTransformer):
    """
    BaseTreeWalker will store a source code string then call the approiate functions in ast. If you
    want to be called as the walker walks you have to inject yourself into the visit_* call
    functions using setattr. Look at the NodeTransformer documentation for the visits expected.

    A visit_String has been added back in as it was removed from the NodeTransformer. This will
    trigger on a call to visit_Constant where the node.value is a string instance.

    If you need to change the original source code you should add yourself to the
    BaseTreeWalker.add_source_changed_handlers function call. These callables will be called after
    the `self.source` is changed. Once in your handler you have to return the string you want as the
    new `self.source`. If you set the `self.source` you will trigger another call to all the
    handlers which will likely cause an infinte loop.
    """

    def __init__(self) -> None:
        super().__init__()
        self.__source = ""
        self.source_changed_handlers = []

    def parse(self) -> AST:
        """
        This just calls ast.parse but passes along the current source str
        """
        return parse(self.source)

    def reparse(self) -> str:
        return unparse(parse(self.source))

    @property
    def source(self) -> str:
        """
        source is the string that will be passed to ast.parse
        type : str
        """
        return self.__source

    @source.setter
    def source(self, newVal: str):
        self.__source = newVal
        for h in self.source_changed_handlers:
            self.__source = h(self, newVal)

    def add_source_changed_handlers(self, *handlers):
        """
        Pass in a callable to register it with the transformer. This will ensure that the callable
        is called when the property self.source is changed. The callable will be passed the
        transformer and the new source string value.
        Arguments:
            handlers : any number of callable objects
        Exceptions:
            ValueError when object fails a callable() check.
        """
        for h in handlers:
            if not callable(h):
                raise ValueError(f"Handler {h} is not a callable object")
            self.source_changed_handlers.append(h)

    def setattr(self, name, callee):
        """
        Register your callable to visit_* you want using this function.
        Arguments:
            name : str matching visit_* method calls. See ast documentation for more details.
            callee : callable object that take two arguments. See example
                def visit_Me(node: ast.AST, transformer: ast.NodeTransformer) -> AST:
                    pass
        """
        _logger.debug(f"setattr {name} to {callee.__module__}.{callee.__qualname__}")
        if not callable(callee):
            raise ValueError(
                f"Callee is expected to be a callable object but got {callee}"
            )
        self.__setattr__(name, callee)

    def visit(self, node):
        """
        This is from Python 3.14 source, ast.py. We need to pass ourself to the visitor function
        otherwise our design falls apart. Replace the default generic_visit with a function that
        takes our NodeTransformer and throws it out. This is so we don't need a conditional to catch
        the case that we don't want to pass ourself.
        """
        method = "visit_" + node.__class__.__name__
        visitor = getattr(self, method, self.generic_visit)
        _logger.debug('Visiting %s', method)
        return visitor(node, self)

    def visit_Constant(self, node, *transformer):
        """
        We are going to catch this so that we can split it off into the string visit without needing
        a constant operator.
        TODO : Add other constant types so this isn't incomplete.
        """
        m = self.generic_visit
        if isinstance(node.value, str):
            # TODO Remove magic string of visit_String
            m = getattr(self, "visit_String", self.generic_visit)
        return m(node, self)

    def generic_visit(self, node: AST, *transformer) -> AST:
        """
        We have this override so that it's valid to pass the transformer around. We will strip out
        the transformer before we pass the function call up to the super class.
        """
        return super().generic_visit(node)

    def register_operator(self, operator, operation: Any):
        """
        register_operator will take in an operator that hasattr set_visitors
        Arguments:
            operator : The container that has the set_visitors attribute
            operation : The value that tells the operator what to do
        Exceptions:
            AttributeError : This will get thrown by Python if it cannot find set_visitors
        """
        operator.register_with_treewalker(self, operation)

    def obfuscate(self) -> str:
        """
        obfuscate will call the functions to parse and visit all the nodes in source.
        """
        _logger.debug("Obfuscating")
        ast = self.parse()
        try:
            ast = self.visit(ast)
        except TreeWalkerError as e:
            _logger.error("Got TreeWalkerError", exc_info=True)
            _logger.error(self.source)
            import sys
            sys.exit(1)
        return unparse(ast)

    def ast_obfuscate_dump(self):
        ast = self.parse()
        ast =  self.visit(ast)
        return dump(ast, indent=2)

    def ast_dump(self):
        a = self.parse()
        return dump(a, indent=2) #, show_empty=True)

    def __getattribute__(self, name: str, /):
        # We probably don't need this anymore.
        # _logger.debug("getattr %s", name)
        return super().__getattribute__(name)


"""
def create_treewalker_from_config(cfg, operators):
    # TODO : I don't think this works anymore
    walker = BaseTreeWalker()
    for f in fields(cfg):
        operators[f.name]().register_with_treewalker(walker, f.default)
        # walker.register_operator(operators[f.name](), f.default)
    return walker
"""


# In another world operators would be of this type but it doesn't matter if the functions are in a
# module or a class instance.
class BaseOperator:
    pass
