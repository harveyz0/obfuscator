from ..opregistry.registry import OperatorRegistry

# TODO I hate that this pattern. It all happens on import
# I should write a different one then allow someone to
# overwrite the decorator. I think we could closure over
_all_operators = OperatorRegistry()


def register_operator(name):
    """
    This function will register your operator with the current operator registry. You should pass in
    a unique name for your operator. The recommendation is to just do ~__name__.replace(".", "_")~.
    If this name is not unique it will step over other operators.

    Arguments:
        name : str being a unique name of your operator

    """

    def reg_op(func):
        return _all_operators.register_operator(name, func)

    return reg_op


# We might need a hook function so that we can go elsewhere whenever an operator is registered but
# I'm not certain yet. The problem is this current design locks us into a singleton operation at the
# module level.
# def register_operator_hook


def get_all_known_operators() -> OperatorRegistry:
    return _all_operators
