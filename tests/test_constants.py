import os
import pprint
import sys
from os.path import join
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.opregistry.registry import Orchestrator
from obfuscator.treewalker import BaseTreeWalker

from . import thelogger
from .snippets import (
    NONE_STRINGS,
    NONE_STRINGS_NAME_MANGLE,
    REMOVE_STRINGS,
    HEX_STRINGS,
    DELETE_STRINGS_ANSWERS,
    REMOVE_STRINGS_JOINED_STR_ANSWERS,
    REMOVE_STRINGS_TEMPLATE_STR_ANSWERS,
    exec_tests,
    joinedstr,
    HEX_TEST_ANSWERS,
    templatestr,
    string_test_data,
)

logger = thelogger.get_logger(__name__)

STR_CONSTANT = "'mystring'"
BSTR_CONSTANT = "b'mystring'"
INT_CONSTANT = "0"
FLOAT_CONSTANT = "0.24"


CONSTANTS = (BSTR_CONSTANT, STR_CONSTANT, INT_CONSTANT, FLOAT_CONSTANT)


class TestConstants(TestCase):

    def test_string_delete(self):
        # BUG : Technically this works but the parsing causes the quotes used to be different. Quote
        # single or double always come out as multiline double quotes """
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(REMOVE_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src, ans in DELETE_STRINGS_ANSWERS():
            orch.walker.source = src
            reval = orch.walker.obfuscate()
            self.assertEqual(reval, ans)

    def test_string_hex(self):
        from obfuscator.operators import names, strings
        cfg = OperationsConfig.from_json(HEX_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src, ans in HEX_TEST_ANSWERS():
            orch.walker.source = src
            reval = orch.walker.obfuscate()
            self.assertEqual(reval, ans)


    @skip('TODO')
    def test_joined_str_none_mangle_names(self):
        # TODO Fix this so it checks answers
        from obfuscator.operators import names, strings

        cfg = OperationsConfig.from_json(NONE_STRINGS_NAME_MANGLE)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for c in templatestr:
            print()
            orch.walker.source = c
            logger.debug(f"Obfuscate on {c!r}")
            result = orch.walker.obfuscate()
            repr(result)

    def test_template_str_hex(self):
        from obfuscator.operators import names, strings
        cfg = OperationsConfig.from_json(HEX_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src in templatestr:
            orch.walker.source = src
            with self.assertRaises(NotImplementedError) as ctx:
                reval = orch.walker.obfuscate()


"""
    def test_funcs(self):
        obf = Obfuscator(test_func)
        print(obf.obfuscate())



    def test_delete_string(self):
        pass
"""
