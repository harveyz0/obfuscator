from enum import StrEnum
from argparse import Namespace, ArgumentParser
from ...current_registry import get_all_known_operators
from ...opregistry import OperationsConfig
from ...opregistry.registry import Orchestrator

class Subcommands(StrEnum):
    DEBUG = "debug"

def debug_subparser(*args):
    import argparse

    parser = ArgumentParser(prog=args[0])
    subparsers = parser.add_subparsers(dest="command")

    debug = subparsers.add_parser("debug", help="Run in debug mode")
    debug.add_argument("--default", action="store_true", help="Use default debug settings")
    debug.add_argument("--operators", action="store_true", help="Enable operator tracing")

    args = parser.parse_args(args[1:])
    return args


def print_default():
    from obfuscator.operators import names, strings, docstrings, expr
    get_all_known_operators().load_default_config()
    print(get_all_known_operators().to_json())
    return 0

def debug_main(parsed: Namespace):
    if parsed.default:
        return print_default()


def main(*args):
    parsed = debug_subparser(*args)
    match parsed.command:
        case Subcommands.DEBUG:
            debug_main(parsed)


