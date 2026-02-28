# names.py
"""
This will keep track of the names we see inside the source code. Holding a database of names we have
seen before and what the should be obfuscated too.
"""

import builtins
from dataclasses import dataclass
from random import choice, choices, randint, seed
from string import ascii_letters, digits


def generate_random_label(k=1) -> str:
    first = choice("_" + ascii_letters)
    return "".join([first] + choices("_" + ascii_letters + digits, k=k - 1))


class SymbolTable:
    def __init__(self, seed_a=None) -> None:
        seed(a=seed_a)


@dataclass
class Identifier:
    """
    Dataclass with default name, obfuscation name, definition and namespace.

    name(str): default variable name
    obfuscation(str): variable name after obfuscation (a random name)
    is_attribute(bool): if True obfuscate this name as attribute
    namespace_name(str): the namespace (None or <class name> or
    <class name>.<function name>)
    """

    name: str
    obfuscation: str
    is_attribute: bool = False
    namespace_name: str = None


class NameMap:
    """
    A wrapper class that will hold a dictionary to allow quick look up of names that has been found in
    the source tree.

    Attributes:
        name_to_obfu    (dict): Mapping of names to their obfuscated versions.
        obfu_to_name    (dict): Mapping of the obfuscated names to their original names.
        current_names    (str): I'm not sure why we need this
        names_size       (int): The constant size the name wants to be.
    """

    def __init__(self, seed_a=None):
        seed(a=seed_a)
        self.name_to_obfu = {}
        self.obfu_to_name = {}
        self.current_namespace = None
        self.names_size = 4

    def __getitem__(self, key):
        return self.name_to_obfu.__getitem__(key)

    def __contains__(self, name: str) -> bool:
        return name in self.name_to_obfu

    def obfu_contains(self, obfu: str) -> bool:
        return obfu in self.obfu_to_name

    def get_name(self, key, default=None):
        return self.name_to_obfu.get(key, default)

    def get_obfu(self, key, default=None):
        return self.obfu_to_name.get(key, default)

    # def get_reversed_names(self) -> Dict[str, Identifier]:
    #    rev = {}
    #    for name, data in self.values():
    #        if data

    # @property
    # def current_namespace(self) -> str:
    #    return self._current_namespace

    # @current_namespace.setter
    # def current_namespace(self, newVal):
    #    self._current_namespace = newVal

    # def clear_namespace(self):
    #    self._current_namespace = None

    def set_namespace_name(self, name: str) -> str:
        namespace = self.current_namespace
        if namespace is not None:
            self.current_namespace += "." + name
        else:
            self.current_namespace = name
        return namespace

    def generate_random_label(self) -> str:
        name = None
        while name is None or name in self.obfu_to_name.keys():
            name = generate_random_label(self.names_size)
        return name

    def get_random_name(
        self, first_name: str, is_attribute: bool = False
    ) -> Identifier:
        """
        This function returns a random variable name.

        >>> Obfuscator("").get_random_name("test").name
        'test'
        >>>
        """
        name = self.get_name(first_name)
        if name is not None:
            if is_attribute:
                name.is_attribute = True
            return name

        name = Identifier(
            first_name,
            self.generate_random_label(),
            is_attribute,
            self.current_namespace,
        )
        return name

    def get_or_add_name(
        self, name: str, is_attribute: bool = False, obfuscate=True
    ) -> Identifier:
        if name in self:
            return self.name_to_obfu[name]
        return self.add_name(name, is_attribute, obfuscate)

    def add_name(
        self, name: str, is_attribute: bool = False, obfuscate=True
    ) -> Identifier:
        new_name = None
        if obfuscate:
            new_name = self.get_random_name(name, is_attribute)
        else:
            new_name = Identifier(name, name, is_attribute)
        self.add(new_name)
        return new_name

    def add(self, name: Identifier):
        self.obfu_to_name[name.obfuscation] = name
        self.name_to_obfu[name.name] = name

    def add_names(self, names: Iterable[str] | str, obfuscate=True):
        if isinstance(names, str):
            names = (names,)
        for n in names:
            self.add_name(n, obfuscate=obfuscate)

    def add_builtins(self, obfuscate=False):
        """
        This will add all the builtins to the names list. If you plan to not
        obfuscate builtins then you have to run this. Otherwise you'll end up
        with obfuscated builtin names
        """
        self.add_names(set(dir() + dir(builtins)), obfuscate=obfuscate)

    @staticmethod
    def obfuscate_names(names: List[str]) -> Dict[str, Identifier]:
        pass
