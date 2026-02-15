from pprint import pprint
from unittest import TestCase

# from obfuscator import Obfuscator
from obfuscator.config import (
    create_treewalker_from_config,
    get_config,
    get_default_config,
)
from obfuscator.operators import names, strings
from obfuscator.opregistry.registry import get_all_known_operators


class TestConfig(TestCase):
    def test_get_config(self):
        c = get_config(get_all_known_operators())
        cfg = get_default_config(get_all_known_operators())
        tw = create_treewalker_from_config(cfg, get_all_known_operators())
        import pudb

        pudb.set_trace()
        for i in cfg:
            print(i)
        # pprint(cfg.asdict())
