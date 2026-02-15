def validate_operator(operator):
    if not hasattr(operator, "get_default_dataclass"):
        raise ValueError(f"Operator of type {operator} is missing get_default function")
    if not hasattr(operator, "set_visitors"):
        raise ValueError(
            f"Expected the operator to have an attribute named set_visitors [{operator}]"
        )
