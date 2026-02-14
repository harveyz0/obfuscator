from unittest import TestCase

from obfuscator import Obfuscator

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
    def test_funcs(self):
        obf = Obfuscator(test_func)
        print(obf.obfuscate())


"""
    def test_constant(self):
        for c in CONSTANTS:
            obf = Obfuscator(c)
            print(obf.obfuscate())

    def test_delete_string(self):
        pass
    """
