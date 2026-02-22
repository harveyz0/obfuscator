import logging
from collections import UserDict
from importlib import import_module
from json import dumps, loads
from pathlib import Path
from pkgutil import iter_modules

from .config import (
    ConfigError,
    OperationsConfig,
    create_treewalker_from_config,
    get_config,
    get_default_config,
    load_config,
    validate_operation,
)
from .registry import OperatorRegistry, validate_operator

logger = logging.getLogger(__name__)

__all__ = [
    ConfigError.__name__,
    OperationsConfig.__name__,
    create_treewalker_from_config.__name__,
    get_config.__name__,
    get_default_config.__name__,
    load_config.__name__,
    validate_operation.__name__,
    OperatorRegistry.__name__,
    validate_operator.__name__,
]


# pkg_dir = Path(__file__).parent
# for _, name, _ in iter_modules([str(pkg_dir)]):
#    if name.startswith("_"):
#        continue
#    module = import_module(f"{__name__}.{name}")
#    if hasattr(module, "__all__"):
#        __all__.extend(module.__all__)
#    else:
#        for attr in dir(module):
#            if not attr.startswith("_"):
#                __all__.append(attr)
#                globals()[attr] = getattr(module, attr)
