
from unittest import TestCase

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import OperationsConfig
from obfuscator.opregistry.registry import Orchestrator

from . import thelogger
from .snippets import (
    ATTRIBUTES,
    ATTRIBUTES_DETERMINISTIC_ANSWERS,
    ATTRIBUTES_NOTHING_ANSWERS,
    DEFAULT,
    NONE_STRINGS_NAME_MANGLE_DETERMINISTIC,
)

logger = thelogger.get_logger(__name__)


class TestAttributes(TestCase):
    def test_attribute_mangle(self):
        from obfuscator.operators import names, strings, docstrings, expr

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE_DETERMINISTIC)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src, ans in zip(ATTRIBUTES, ATTRIBUTES_DETERMINISTIC_ANSWERS):
            orch.walker.source = src
            results = orch.walker.obfuscate()
            # print("[", repr(c), ", ", repr(results), "],", sep="")
            self.assertEqual(results, ans)

    def test_attribute_nothing(self):
        from obfuscator.operators import names, strings, docstrings, expr
        # from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(DEFAULT)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src, ans in zip(ATTRIBUTES, ATTRIBUTES_NOTHING_ANSWERS):
            orch.walker.source = src
            results = orch.walker.obfuscate()
            # print("[", repr(c), ", ", repr(results), "],", sep="")
            self.assertEqual(results, ans)
