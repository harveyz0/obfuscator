import logging
from sys import stdout


def _getLogger(name, level=logging.DEBUG):
    # logging.getLogger().handlers.clear()
    this_logger = logging.getLogger(name)
    this_logger.setLevel(level=level)
    handler = logging.StreamHandler(stream=stdout)
    handler.setFormatter(logging.Formatter("%(levelname)s:%(name)s:%(message)s"))
    handler.setLevel(level)
    this_logger.addHandler(handler)
    this_logger.propagate = True
    return this_logger


logger = _getLogger(__name__)
