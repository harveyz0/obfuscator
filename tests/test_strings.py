from unittest import TestCase, skip
from obfuscator.operators.strings import visit_Joinedstr_hex

from obfuscator.current_registry import get_all_known_operators
from ast import dump, parse, unparse

from .snippets import hex_test_data


joinedstr = [

    "f'do this other foo {foo(a):.2f}'",
    "f'do this other foo {foo(a):.2f} another string {boo(b):} {coo(c)}'",

]
class TestStrings(TestCase):
    def test_visit_Joinedstr_hex(self):
        # import pudb ; pudb.set_trace()
        for s in hex_test_data:
            node = parse(s)
            n = visit_Joinedstr_hex(node.body[0].value, None)
            print(dump(n, indent=2))
            print(repr(unparse(n)))

    def test_string_hex(self):
        from obfuscator.operators import names, strings
        # import pudb ; pudb.set_trace()

        empties = []
        cfg = OperationsConfig.from_json(HEX_STRINGS)
        orch = Orchestrator(get_all_known_operators())
        orch.opregistry.operations = cfg
        orch.register_with_treewalker()
        for src in hex_test_data:
            orch.walker.source = src
            reval = orch.walker.obfuscate()
            print(repr(reval))
            #self.assertEqual(reval, c[1])
