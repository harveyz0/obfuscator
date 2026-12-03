#!/usr/bin/env python3
import argparse
import os
import logging

from ...helpers import ast_dump_noop, run_standard_walker, ast_dump_standard_walker, create_orchestrator, create_default_orchestrator

def parse_args(args: list[str] | None=None):
    parser = argparse.ArgumentParser(
        prog=args[0] if args is not None and len(args) else "obfuscate",
        description="Obfuscate a source file using a config.",
    )
    parser.add_argument("-d", "--default", action='store_true', help="Print the default config", default=False)
    parser.add_argument(
        "-o", "--obfuscate",
        action="store_true",
        help="Run the obfuscation pass.",
        default=False,
    )
    parser.add_argument(
        "-s", "--source",
        required=False,
        type=_readable_file,
        metavar="PATH",
        help="Path to the source file to process.",
    )
    parser.add_argument(
        "-c", "--config",
        required=False,
        type=_readable_file,
        metavar="PATH",
        help="Path to the JSON config file.",
    )
    parser.add_argument("--dump", "-u", required=False, default=False, action='store_true', help="Run code through parse and unparse and print result")
    parser.add_argument("--quiet", "-q", action='store_true', default=False, help="Turn logging off")
    parser.add_argument("--verbose", "-v", action='store_true', default=False, help="Turn on debug logging")
    parser.add_argument("-t", "--tree", required=False, action='store_true', help="Print out the AST dump instead of the code")

    return parser.parse_args(args[1:])


def logging_setup(quiet: bool=False, verbose: bool=False):
    if quiet:
            level = logging.CRITICAL + 1   # nothing gets through
    elif verbose:
            level = logging.DEBUG
    else:
            level = logging.INFO
    logging.getLogger("pudb").setLevel(logging.WARNING)
    return logging.basicConfig(level=level)


def _readable_file(path):
    if not os.path.isfile(path):
        raise argparse.ArgumentTypeError(f"file not found: {path}")
    if not os.access(path, os.R_OK):
        raise argparse.ArgumentTypeError(f"file not readable: {path}")
    return path


def read_file(path):
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return f.read()

def obfuscator(*args):
    a = parse_args(args)
    logging_setup(a.quiet, a.verbose)
    if a.default:
        from ...operators import names, strings, docstrings, expr
        from ...opregistry import config
        from ...current_registry import get_all_known_operators
        print(config.get_config(get_all_known_operators()).to_json(indent=2))
        return 0

    _readable_file(a.source)
    source = read_file(a.source)
    if a.tree and a.config is None:
        print(ast_dump_standard_walker(source, None))
        return 0
    elif a.dump:
        print(ast_dump_noop(source))
        return 0


    _readable_file(a.config)
    cfg = read_file(a.config)
    if a.tree and a.obfuscate:
        orch = create_orchestrator(source, cfg)
        print(orch.walker.ast_obfuscate_dump())
        return 0
    if a.tree:
        print(ast_dump_standard_walker(source, cfg))
        return 0
    print(run_standard_walker(source, cfg))
    return 0


def main():
    from sys import argv
    obfuscator(*argv)

if __name__ == "__main__":
    main()
