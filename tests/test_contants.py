import os
import pprint
import sys

from obfuscator.config import create_treewalker_from_config, get_default_config
from obfuscator.opregistry.registry import get_all_known_operators

pprint.pprint(sys.path)
print(os.getcwd())
from unittest import TestCase

from obfuscator.treewalker import BaseTreeWalker

from .snippets import exec_tests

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
        import pudb

        pudb.set_trace()
        from obfuscator.operators import names, strings

        # obf = Obfuscator()
        obf = create_treewalker_from_config(
            get_default_config(get_all_known_operators()), get_all_known_operators()
        )
        cnt = 0
        for e in exec_tests:
            obf.source = e
            print(obf.obfuscate())
            cnt += 1
            if cnt > 5:
                return

    def test_constant(self):
        from obfuscator.operators import names, strings

        obf = create_treewalker_from_config(
            get_default_config(get_all_known_operators()), get_all_known_operators()
        )
        # obf = Obfuscator()
        for c in CONSTANTS:
            obf.source = c
            print(obf.obfuscate())


"""
    def test_funcs(self):
        obf = Obfuscator(test_func)
        print(obf.obfuscate())



    def test_delete_string(self):
        pass
"""
