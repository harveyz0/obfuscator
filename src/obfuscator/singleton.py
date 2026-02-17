from .treewalker import BaseTreeWalker

# The current treewalker for this instance
_current_treewalker = None


def get_current_treewalker() -> BaseTreeWalker:
    return _current_treewalker


def set_current_treewalker(newTreewalker: BaseTreeWalker):
    _current_treewalker = newTreewalker
