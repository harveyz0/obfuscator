import logging
import sys
from pprint import pprint
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators

# from obfuscator import Obfuscator
from obfuscator.operators import names, strings
from obfuscator.opregistry import *

from . import thelogger

# from obfuscator.opregistry.config import (
#    ConfigError,
#    OperationsConfig,
#    get_default_config,
# )
# from obfuscator.opregistry.register import get_all_known_operators


logger = thelogger.get_logger(__name__)

JSON_CONFIG = (
    '{"obfuscator_operators_names": {"mangle_builtins": false, "operation": "NONE"}, "obfuscator_operators_strings": "NONE"}',
    '{"obfuscator_operators_names": {"mangle_builtins": true, "operation": "MANGLE"}, "obfuscator_operators_strings": "delete"}',
)

JSON_ERROR_CONFIG = (
    '{"obfuscator_operators_names": {"mangle_builtins": true, "operation": "NOT A VALUE"}, "obfuscator_operators_strings": "STRING ME A SANDWICH"}',
)

MUTATE_FILENAME = "test_config_mutate_dump.json"


class TestConfig(TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mutatorConfig = None
        return super().setUpClass()

    # def test_get_config(self):
    #    cfg = get_default_config(get_all_known_operators())
    #    for i in cfg:
    #        print(i)

    """
    @skip("shit now")
    def test_dump_config(self):
        cfg = get_all_known_operators().load_default_config()
        cfg = get_config(get_all_known_operators())
        jsonstr = cfg.dump("test_config_dump.json")
        self.assertEqual(JSON_CONFIG[0], jsonstr)

    # @skip("Don't care right now")
    def test_changed_config(self):
        ops = get_all_known_operators()
        cfg = ops.load_default_config()
        for k, m in ops.items():
            cur = cfg[k]
            for o in m().Operations:
                if o != cur:
                    cfg[k] = o
                    break
        ops.operations = cfg
        self.mutatorConfig = cfg

    """

    @skip("done")
    def test_dump_mutated_config(self):
        ops = get_all_known_operators()
        cfg = ops.load_default_config()
        for k, m in ops.items():
            cur = cfg[k]
            for o in m().Operations:
                if o != cur:
                    cfg[k] = o
                    break
        ops.operations = cfg
        cfg.dump(MUTATE_FILENAME)

    def test_load_from_json(self):
        cfg = OperationsConfig.from_json(JSON_CONFIG[1])
        logger.debug(cfg.data)

    def test_load_from_json_error(self):
        ops = get_all_known_operators()
        cfg = OperationsConfig.from_json(JSON_ERROR_CONFIG[0])
        with self.assertRaises(ConfigError) as ctx:
            ops.operations = cfg
        print()
        logger.debug(ctx.exception)
