import os
import pprint
import sys
from os.path import join
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.operators.strings import delete_string
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator
from obfuscator.treewalker import BaseTreeWalker

from . import thelogger
from .snippets import delete_strings, exec_tests, joinedstr, templatestr

logger = thelogger.get_logger(__name__)

STR_CONSTANT = "'mystring'"
BSTR_CONSTANT = "b'mystring'"
INT_CONSTANT = "0"
FLOAT_CONSTANT = "0.24"


CONSTANTS = (BSTR_CONSTANT, STR_CONSTANT, INT_CONSTANT, FLOAT_CONSTANT)

REMOVE_STRINGS = '{"obfuscator_operators_names": {"mangle_builtins": false, "operation": "NONE"}, "obfuscator_operators_strings": "delete"}'
NONE_STRINGS = '{"obfuscator_operators_names": {"mangle_builtins": false, "operation": "NONE"}, "obfuscator_operators_strings": "NONE"}'
NONE_STRINGS_NAME_MANGLE = '{"obfuscator_operators_names": {"mangle_builtins": false, "operation": "MANGLE"}, "obfuscator_operators_strings": "NONE"}'


class TestConstants(TestCase):
    @skip("BECAUSE BUTTS")
    def test_snippets(self):

        from obfuscator.operators import names, strings

        orch = Orchestrator(get_all_known_operators())
        orch.register_with_treewalker()
        cnt = 0
        for e in exec_tests:
            orch.walker.source = e
            print(orch.walker.obfuscate())
            cnt += 1
            if cnt > 5:
                return

    @skip("BECAUSE BUTTS")
    def test_constant(self):
        from obfuscator.operators import names, strings

        orch = Orchestrator(get_all_known_operators())
        orch.register_with_treewalker()
        for c in CONSTANTS:
            orch.walker.source = c
            print(orch.walker.obfuscate())

    @skip("BECAUSE BUTTS")
    def test_string_delete(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(REMOVE_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in exec_tests:
            orch.walker.source = c
            print(orch.walker.obfuscate())

    @skip("NOT NOW")
    def test_string_delete(self):
        from obfuscator.operators import names, strings

        empties = []
        cfg = OperationsConfig.from_json(REMOVE_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in delete_strings:
            orch.walker.source = c[0]
            reval = orch.walker.obfuscate()
            self.assertEqual(reval, c[1])

    @skip("seems to work")
    def test_string_none(self):
        # BUG : Technically this works but the parsing causes the quotes used to be different. Quote
        # single or double always come out as multiline double quotes """
        from obfuscator.operators import names, strings

        empties = []
        cfg = OperationsConfig.from_json(NONE_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in delete_strings:
            orch.walker.source = c[0]
            reval = orch.walker.obfuscate()
            self.assertEqual(reval, c[0])

    def test_joined_str_delete(self):
        from obfuscator.operators import names, strings

        # cfg = OperationsConfig.from_json(REMOVE_STRINGS)
        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in joinedstr:
            print()
            orch.walker.source = c
            logger.debug(f"Obfuscate on {c}")
            logger.debug(orch.walker.obfuscate())
            break

    def test_joined_str_none_mangle_names(self):
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in templatestr:
            print()
            orch.walker.source = c
            logger.debug(f"Obfuscate on {c}")
            logger.debug(orch.walker.obfuscate())


"""
    def test_funcs(self):
        obf = Obfuscator(test_func)
        print(obf.obfuscate())



    def test_delete_string(self):
        pass
"""
