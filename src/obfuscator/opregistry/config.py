from collections import UserDict
from dataclasses import asdict, is_dataclass
from json import JSONEncoder, dumps, loads
from typing import Callable, Self


class _EnhancedJSONEncoder(JSONEncoder):
    def default(self, o):
        if is_dataclass(o):
            return asdict(o)
        return super().default(o)


class ConfigError(Exception):
    pass


class OperationsConfig(UserDict):
    """
    OperationsConfig is just a container of a dictionary object. Each key is the unique name of an
    operator. While the value is the operation expected of that operator. This class does not
    validate the operation has it does not have a reference to the actual operator.
    """

    def register_operation(self, name, value):
        """
        OperationsConfig.register_operation will just insert the key value pair into the dictionary.
        """
        super().__setitem__(name, value)

    def to_json(self, cls=_EnhancedJSONEncoder, **kwargs) -> str:
        """
        OperationsConfig.to_json just returns the call to `json.dumps`. It is expected that the
        operations values are serializable to JSON
        """
        return dumps(self.data, cls=cls, **kwargs)

    def to_dict(self, **kwargs) -> dict:
        return self.data

    def dump(self, filename) -> str:
        d = self.to_json()
        with open(filename, "w") as f:
            f.write(d)
        return d

    @classmethod
    def from_json(cls, jsobj: str) -> Self:
        """
        OperationsConfig.from_json will call `json.loads` on a string object representing a JSON
        object.
        Return: Instance of `OperationsConfig`
        """
        return cls(**loads(jsobj))

    @classmethod
    def from_dict(cls, operators: dict) -> Self:
        # This will probably just be the get_config function
        d = cls()
        for k, v in operators.items():
            d.register_operation(k, v().get_default_operation())
        return d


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
        c.register_operation(k, v().get_default_operation())
    return c


def validate_operation(operation, optype: Callable):
    """
    opregistry.config.validate_operation is a convince function that will check that the operation
    argument is a type of optype.

    Argument:
        operation : This should be a valid value for whatever type if optype
        optype : This should be some callable that accepts operation as an argument and returns the
        correct instance of the operations expected by an operator.

    Exceptions:
        opregistry.config.ConfigError : Will be thrown if the call to optype(operation) throws an
        Exception
    """
    if isinstance(operation, optype):
        return operation
    try:
        return optype(operation)
    except Exception:
        raise ConfigError(
            f"{optype.__module__}.{optype.__qualname__} Do not know operation {operation}"
        )


def get_default_config(operators: dict):
    return get_config(operators)


def load_config(jstr: str, operators):
    c = get_config(operators)
    jsobj = loads(jstr)
