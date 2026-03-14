from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator

from . import thelogger
from .snippets import ATTRIBUTES, NAMES, NONE_STRINGS_NAME_MANGLE, test_func, NONE_STRINGS 

logger = thelogger.get_logger(__name__)


class TestNames(TestCase):
    def test_attribute_mangle(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in ATTRIBUTES:
            orch.walker.source = c
            results = orch.walker.obfuscate()
            print("[", repr(c), ", ", repr(results), "],", sep="")

    @skip('nope')
    def test_attribute_nothing(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in ATTRIBUTES:
            orch.walker.source = c
            results = orch.walker.obfuscate()
            print("[", repr(c), ", ", repr(results), "],", sep="")
