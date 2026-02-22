import logging

logger = logging.getLogger(__name__)

from . import OperatorRegistry

_all_operators = OperatorRegistry({})


def register_operator(name):
    def reg_op(func):
        return _all_operators.register_operator(name, func)

    return reg_op


# We might need a hook function so that we can go elsewhere whenever an operator is registered but
# I'm not certain yet. The problem is this current design locks us into a singleton operation at the
# module level.
# def register_operator_hook


def get_all_known_operators() -> OperatorRegistry:
    return _all_operators
