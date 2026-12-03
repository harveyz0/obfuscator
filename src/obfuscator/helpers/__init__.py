
from ..opregistry import OperationsConfig
from ..current_registry import get_all_known_operators
from ..opregistry.registry import Orchestrator


def create_orchestrator(source: str, cfg: str)-> Orchestrator:
    from obfuscator.operators import names, strings, expr

    cfg = OperationsConfig.from_json(cfg)
    orch = Orchestrator(get_all_known_operators())
    orch.opregistry.operations = cfg
    orch.register_with_treewalker()
    orch.walker.source = source
    return orch

def create_default_orchestrator(source: str) -> Orchestrator:
    from obfuscator.operators import names, strings, expr

    #cfg = OperationsConfig()
    orch = Orchestrator(get_all_known_operators())
    orch.register_with_treewalker()
    orch.walker.source = source
    return orch


def run_standard_walker(source: str, cfg: str):
    """
    Import the builtin operators then load the config and return
    the output of the obfuscate function on the operator.

    You should be able to import your own operators before
    calling this and they'll get picked up in our singleton
    get_all_known_operators call.

    Arguments:
      source : str : The source code you want to pass to the TreeWalker
      cfg : str : Its expected to be JSON that can be parsed by the OperationsConfig
    """
    return create_orchestrator(source, cfg).walker.obfuscate()

def ast_dump_standard_walker(source: str, cfg: str):
    if cfg is None or cfg == "":
        return create_default_orchestrator(source).walker.ast_dump()
    return create_orchestrator(source, cfg).walker.ast_dump()



def ast_dump_noop(source: str):
    return create_default_orchestrator(source).walker.reparse()
