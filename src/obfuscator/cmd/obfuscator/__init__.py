#!/usr/bin/env python3
import argparse
import os

from ...helpers import run_standard_walker, ast_dump_standard_walker, create_orchestrator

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
        "-c", "--source",
        required=False,
        type=_readable_file,
        metavar="PATH",
        help="Path to the source file to process.",
    )
    parser.add_argument(
        "-f", "--config",
        required=False,
        type=_readable_file,
        metavar="PATH",
        help="Path to the JSON config file.",
    )
    parser.add_argument("-t", "--tree", required=False, action='store_true', help="Print out the AST dump instead of the code")


    return parser.parse_args(args[1:])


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
    if a.default:
        from ...operators import names, strings, docstrings, expr
        from ...opregistry import config
        from ...current_registry import get_all_known_operators
        print(config.get_config(get_all_known_operators()).to_json(indent=2))
        return 0

    _readable_file(a.config)
    _readable_file(a.source)
    cfg = read_file(a.config)
    source = read_file(a.source)
    if a.tree and a.obfuscate:
        a = create_orchestrator(source, cfg)
        print(a.walker.ast_obfuscate_dump())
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
