import logging
import sys
from pprint import pprint
from unittest import TestCase, skip

from obfuscator.current_registry import get_all_known_operators
from json import dumps

# from obfuscator import Obfuscator
from obfuscator.operators import names, strings
from obfuscator.opregistry import *
from .snippets import DO_ALL

from . import thelogger

# from obfuscator.opregistry.config import (
#    ConfigError,
#    OperationsConfig,
#    get_default_config,
# )
# from obfuscator.opregistry.register import get_all_known_operators


logger = thelogger.get_logger(__name__)

JSON_CONFIG = (
    '{"obfuscator_operators_names": {"mangle_builtins": false, "operation": "NONE", "seed": null}, "obfuscator_operators_strings": "NONE"}',
    '{"obfuscator_operators_names": {"mangle_builtins": true, "operation": "MANGLE", "seed": null}, "obfuscator_operators_strings": "delete"}',
)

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

MUTATE_FILENAME = "test_config_mutate_dump.json"
DEFAULT_FILENAME = "test_default_config.json"


class TestConfig(TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.mutatorConfig = None
        return super().setUpClass()

    # def test_get_config(self):
    #    cfg = get_default_config(get_all_known_operators())
    #    for i in cfg:
    #        print(i)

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
        print()
        logger.debug(ctx.exception)
