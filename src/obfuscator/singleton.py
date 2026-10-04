from .treewalker import BaseTreeWalker
from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry.registry import Orchestrator
from obfuscator.opregistry import OperationsConfig

# The current treewalker for this instance
_current_treewalker = None


def get_current_treewalker() -> BaseTreeWalker:
    return _current_treewalker


def set_current_treewalker(newTreewalker: BaseTreeWalker):
    _current_treewalker = newTreewalker


def from_config(cfg: dict) -> Orchestrator:
    opcfg = OperationsConfig.from_json(cfg)
    orch = Orchestrator(get_all_known_operators())
    orch.opregistry.operations = opcfg
    orch.register_with_treewalker()
    return orch

