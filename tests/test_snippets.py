
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator

from .snippets import NAMES, test_func, NONE_STRINGS_NAME_MANGLE, exec_tests
from . import thelogger
logger = thelogger.get_logger(__name__)


class TestAll(TestCase):
    def test_all(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in exec_tests:
            orch.walker.source = c
            results = orch.walker.obfuscate()
            print('[', repr(c), ', ', repr(results), '],', sep='')
