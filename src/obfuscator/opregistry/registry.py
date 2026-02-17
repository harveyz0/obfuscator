import logging

logger = logging.getLogger(__name__)

_all_operators = {}


def register_operator(name):
    def reg_op(func):
        logger.debug(f"Register operator {name} = {func}")
        _all_operators[name] = func

    return reg_op


def get_all_known_operators() -> dict:
    return _all_operators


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
