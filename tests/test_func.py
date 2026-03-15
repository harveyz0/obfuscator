
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator

from .snippets import NAMES_ANSWERS, test_func, NONE_STRINGS_NAME_MANGLE, DO_ALL, DO_ALL_HEX
from . import thelogger


logger = thelogger.get_logger(__name__)


class TestFunc(TestCase):
    def test_func_all(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(DO_ALL)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in test_func:
            orch.walker.source = c
            print(orch.walker.obfuscate())
            print(c)

    def test_func_all_hex(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(DO_ALL_HEX)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in test_func:
            orch.walker.source = c
            print(orch.walker.obfuscate())
            print(c)
