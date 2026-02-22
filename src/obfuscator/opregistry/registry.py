from .config import OperationsConfig


class OperatorRegistry:
    def __init__(self, operators) -> None:
        self.operators = {}
        self.__operations = OperationsConfig()

    @property
    def operations(self):
        return self.__operations

    @operations.setter
    def operations(self, newOps):
        self.__operations = OperationsConfig()
        for k, v in newOps.items():
            self.register_operation(k, v)

    def register_operator(self, name, func):
        validate_operator(func())
        logger.debug(f"Register operator {name} = {func}")
        self.operators[name] = func
        self.register_operation(name, self.get_callable(name).get_default_operation())

    def register_operation(self, name, operation):
        self.__operations.register_operation(
            name, self.get_callable(name).validate_operation(operation)
        )

    def get_callable(self, name):
        return self.operators[name]()

    def get_operation(self, name):
        return self.operations[name]

    def __setitem__(self, name, func):
        self.register_operator(name, func)

    def __getitem__(self, name):
        return self.operators.__getitem__(name)

    def items(self):
        return self.operators.items()

    def to_json(self) -> str:
        return self.operations.to_json()

    def load_default_config(self) -> OperationsConfig:
        for k, v in self.operators.items():
            self.register_operation(k, v().get_default_operation())
        return self.operations

    def check_for_overlap(self):
        raise NotImplementedError("TODO")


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
