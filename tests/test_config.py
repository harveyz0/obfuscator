import logging
import sys
from pprint import pprint
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from json import dumps

from obfuscator.operators import names, strings
from obfuscator.opregistry import *
from .snippets import DO_ALL

from . import thelogger


logger = thelogger.get_logger(__name__)

JSON_ERROR_CONFIG = dumps(
    {
        "obfuscator_operators_names": {
            "mangle_builtins": False,
            "operation": "NOT A VALUE",
            "randomizer": "DETERMINISTIC",
            "mangle_attributes": True,
            "seed": 888,
        },
        "obfuscator_operators_strings": "STRING ME A SANDWICH",
    }
)

DEFAULT_FILENAME = "test_default_config.json"


class TestConfig(TestCase):
    @skip('I only use this to get a new config json')
    def test_dump_default_json(self):
        from obfuscator.operators import names, strings

        cfg = get_all_known_operators().load_default_config()
        logger.debug(f"{cfg.to_json()}")
        cfg.dump(DEFAULT_FILENAME)

    def test_load_from_json(self):
        try:
            cfg = OperationsConfig.from_json(DO_ALL)
        except Exception as e:
            self.fail(msg=f'Got error when trying to parse JSON {e!r}')

    def test_load_from_json_error(self):
        ops = get_all_known_operators()
        cfg = OperationsConfig.from_json(JSON_ERROR_CONFIG)
        with self.assertRaises(ConfigError) as ctx:
            ops.operations = cfg
        logger.debug(ctx.exception)
