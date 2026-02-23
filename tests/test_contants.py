import os
import pprint
import sys
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from obfuscator.opregistry import *
from obfuscator.treewalker import BaseTreeWalker

from . import thelogger
from .snippets import exec_tests

logger = thelogger.get_logger(__name__)

STR_CONSTANT = "'mystring'"
BSTR_CONSTANT = "b'mystring'"
INT_CONSTANT = "0"
FLOAT_CONSTANT = "0.24"


CONSTANTS = (STR_CONSTANT, INT_CONSTANT, FLOAT_CONSTANT)

test_func = """
def toeplitz_multiplication(u, c, r=None):
    n = len(u)
    if r is None:
        r = c
    u1 = zeros((2*n))
    u1[0:n] = u

    c = np.concatenate((c, [0], r[-1:0:-1]))

    y1 = circulant_multiplication(u1, c)

    return y1[0:n]
"""


class TestConstants(TestCase):
    def test_snippets(self):

        from obfuscator.operators import names, strings

        # obf = Obfuscator()
        reg = get_all_known_operators()
        # reg = get_config(get_all_known_operators())
        walker = BaseTreeWalker.from_OperatorRegistry(reg)
        cnt = 0
        for e in exec_tests:
            walker.source = e
            print(walker.obfuscate())
            cnt += 1
            if cnt > 5:
                return

    @skip("BECAUSE BUTTS")
    def test_constant(self):
        from obfuscator.operators import names, strings

        walker = BaseTreeWalker.from_OperatorRegistry(get_all_known_operators())
        # obf = Obfuscator()
        for c in CONSTANTS:
            walker.source = c
            print(walker.obfuscate())


"""
    def test_funcs(self):
        obf = Obfuscator(test_func)
        print(obf.obfuscate())



    def test_delete_string(self):
        pass
"""
