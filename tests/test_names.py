from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator

from .snippets import NAMES_ANSWERS, test_func, NONE_STRINGS_NAME_MANGLE
from . import thelogger


logger = thelogger.get_logger(__name__)


class TestNames(TestCase):
    @skip("MOVE")
    def test_name_mangle(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in test_func:
            orch.walker.source = c
            print(orch.walker.obfuscate())
            print(c)


    def test_name_mangles_and_check(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src, ans in NAMES_ANSWERS:
            orch.walker.source = src
            results = orch.walker.obfuscate()
            self.assertEqual(ans, results)
