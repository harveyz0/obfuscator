from unittest import TestCase

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator

from .snippets import NAMES, test_func

NAME_MANGLE = '{"obfuscator_operators_names": {"mangle_builtins": true, "operation": "MANGLE"}, "obfuscator_operators_strings": "delete"}'


class TestNames(TestCase):
    def test_name_mangle(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in test_func:
            orch.walker.source = c
            print("OBFUUUU\n", orch.walker.obfuscate())
