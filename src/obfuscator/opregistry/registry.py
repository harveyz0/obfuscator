import logging

from obfuscator.treewalker import BaseTreeWalker

from .config import OperationsConfig

logger = logging.getLogger(__name__)



class OperatorRegistry:
    """
    OperatorRegistry will contain both the operators and they're callable holders as well as the
    operations we want each of the operators to carry out.

    Args:
        operators (dict) : A unique name as the key and the callable object that returns the holder
        for all the callable attributes we expect an operator to have.
    """

    def __init__(self, **operators) -> None:
        self.operators = {}
        self.__operations = OperationsConfig()
        for k, v in operators.items():
            self.register_operator(k, v)

    @property
    def operations(self):
        """
        OperatorRegistry.operations (OperationsConfig) is an instance of OperationsConfig that will
        contain all the operations expected for a run of the tree walker.
        You should overwrite this if you want to change the operations. Setting this will trigger a
        call to `self.register_operation` and all the exceptions that come with that.
        """
        return self.__operations

    @operations.setter
    def operations(self, newOps: dict):
        self.__operations = OperationsConfig()
        for k, v in newOps.items():
            self.register_operation(k, v)

    def register_operator(self, name, func):
        """
        OperatorRegistry.register_operator will put an operator into the dictionary of
        self.operators and then self.register_operation.

        Arguments:
            name: str name of the operator.
            func: A holder for the particular callables that make an operator

        Exceptions:
            ValueError : This is raised when an operator by the same name already exists in the
            dictionary.
            AttributeError : If func does not contain a function called `get_default_operation` that
            takes no arguments.
        """
        if name in self.operators:
            raise ValueError(f"Operator of type {name} already exists")
        validate_operator(func())
        logger.debug(f"Register operator {name} = {func.__module__}.{func.__qualname__}")
        self.operators[name] = func
        self.register_operation(name, self.get_callable(name).get_default_operation())

    def register_operation(self, name, operation):
        """
        OperatorRegistry.register_operation will take the name of an operator and an operation.
        Validate with the operator that operation is legal and then make that the wanted operation.

        Arguments:
            name : str name that references the operator we want
            operation : Any value that the operator deems valid

        Exception:
            opregistry.config.ConfigError : Will be raised from a call to the operators
            `validate_operation`
            AttributeError : Will be raised if the callable from gotten from name does not have a
            function taking one argument by the name of `validate_operation`

        """
        self.__operations.register_operation(
            name, self.get_callable(name).validate_operation(operation)
        )

    def get_callable(self, name):
        """
        OperatorRegistry.get_callable will return the actually callable instance that contains the
        expected functions.

        Arguments:
            name : str being the name of the operator we need

        Exception:
            If the value stored alongside the name is not callable it'll throw an exception I just
            don't know which one.

        """
        return self.operators[name]()

    def get_operation(self, name):
        return self.operations[name]

    def __setitem__(self, name, func):
        self.register_operator(name, func)

    def __getitem__(self, name):
        """
        This is just a convince function so that we can key the name on ourself.
        """
        return self.operators.__getitem__(name)

    def __iter__(self):
        return self.operators.__iter__()

    def items(self):
        """
        Convince function so that we can call down to the dictionary stored in operators without
        needing to do so directly
        """
        return self.operators.items()

    def to_json(self) -> str:
        """
        OperatorRegistry.to_json just calls through to the `OperationsConfig.to_json` function so
        that it's easy to build out the config.
        """
        return self.operations.to_json()

    def load_default_config(self) -> OperationsConfig:
        """
        OperatorRegistry.load_default_config will build out the OperationsConfig stored in
        self.operators to be consistent with the operators currently stored in the registry. It does
        this by calling the `get_default_operation` on every operator.

        Exceptions:
            AttributeError: If the operator does not have the callable `get_default_operation`

        Return:
            self.operations : OperationsConfig
        """
        for k, v in self.operators.items():
            self.register_operation(k, v().get_default_operation())
        return self.operations

    def check_for_overlap(self):
        """
        OperatorRegistry.check_for_overlap will look at all the requested visitors each operator
        wants and see if any of them want the same visitor.
        """
        raise NotImplementedError("TODO")

    def register_prebuilts(self):
        pass

    def get_walker(self, walker_type=BaseTreeWalker):
        raise NotImplementedError()

class Orchestrator:
    def __init__(self, operators: dict | OperatorRegistry, walkertype=BaseTreeWalker) -> None:
        if isinstance(operators, OperatorRegistry):
            self.opregistry = operators
        elif isinstance(operators, dict):
            self.opregistry = OperatorRegistry(**operators)
        else:
            raise ValueError(
                f"operators should be either a dictionary or OperatorRegistry, {type(operators)}"
            )
        self.walker = walkertype()

    def set_operation(self, name, operation):
        self.opregistry.register_operation(name, operation)

    def register_with_treewalker(self):
        for k in self.opregistry:
            try:
                op = self.opregistry.get_operation(k)
            # The KeyError gets thrown by the get_operation when
            # a key doesn't exist in the required config
            except KeyError:
                # So we will just skip registering that operator.
                continue
            self.walker.register_operator(self.opregistry.get_callable(k), op)
        return self.walker

    def clear_walker(self, walkertype=BaseTreeWalker):
        self.walker = walkertype()

    @classmethod
    def from_config(cls, cfg: dict | OperationsConfig, operators: dict | OperatorRegistry):
        c = OperationsConfig(**cfg)
        my = cls(operators=operators)
        o = cfg
        if isinstance(cfg, dict):
            o = OperationsConfig(**cfg)
        elif not isinstance(cfg, OperationsConfig):
            raise TypeError(f"Expected cfg to be of type dict or OperationsConfig got {type(cfg)}")
        my.opregistry.operations = o
        my.register_with_treewalker()
        return my

"""
def check_for_overlap(operators):
    visitors = []
    overlaps = []
    for m in operators:
        o = set(visitors) & set(m.visitors_requested())
        if 0 != len(o):
            overlaps.extend(o)
            continue
        visitors.extend(m.visitors_requested())
    return visitors, overlaps
"""


def validate_operator(operator):
    if not hasattr(operator, "validate_operation"):
        raise ValueError(
            f"Operator of type {operator} is missing validate_operation function"
        )
    # if not hasattr(operator, "set_visitors"):
    #    raise ValueError(
    #        f"Expected the operator to have an attribute named set_visitors [{operator}]"
    #    )
    if not hasattr(operator, "Operations"):
        raise AttributeError(
            f"Expected the operator to have an attribute named Operations [{operator}]"
        )
