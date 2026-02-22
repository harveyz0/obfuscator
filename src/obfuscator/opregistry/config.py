from collections import UserDict
from enum import Enum
from json import dumps, loads

from ..treewalker import BaseTreeWalker


class ConfigError(Exception):
    pass


class OperationsConfig(UserDict):
    def register_operation(self, name, value):
        super().__setitem__(name, value)

    def to_json(self) -> str:
        return dumps(self.data)

    def dump(self, filename) -> str:
        d = self.to_json()
        with open(filename, "w") as f:
            f.write(d)
        return d

    @classmethod
    def from_json(cls, jsobj: str) -> OperationsConfig:
        return cls(**loads(jsobj))


def get_config(operators: dict) -> OperationsConfig:
    """
    get_config will take a dictionary that is expected to be a valid operator. We expect the
    operator to have the :func:`get_default` in order to build out a dataclass.

    Arguments:
        operators: dict, str: :type that passes function operators.validate_operator:

    Return:
        dataclasses.dataclass
        We return the result from make_dataclass
    """
    c = OperationsConfig()
    for k, v in operators.items():
        c.register_operator(k, v().get_default_operation())
    return c


def validate_operation(operation: str, optype: Enum):
    if isinstance(operation, optype):
        return operation
    try:
        return Operations(operation)
    except ValueError:
        raise ConfigError(f"{operator_name} Do not know operation {operation}")


def get_default_config(operators: dict):
    return get_config(operators)


def create_treewalker_from_config(cfg, operators):
    walker = BaseTreeWalker()
    for f in fields(cfg):
        operators[f.name]().register_with_treewalker(walker, f.default)
        # walker.register_operator(operators[f.name](), f.default)
    return walker


def load_config(jstr: str, operators):
    c = get_config(operators)
    jsobj = loads(jstr)
