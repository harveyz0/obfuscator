# names.py
"""
This will keep track of the names we see inside the source code. Holding a database of names we have
seen before and what the should be obfuscated too.
"""

import builtins
import hashlib
from dataclasses import dataclass
from itertools import starmap
from random import Random
# from secrets import choice
import secrets
from string import ascii_letters, digits
from typing import List, Iterable, Dict
import logging
from ...treewalker.exceptions import TreeWalkerError

# def generate_random_label(k=1) -> str:
#    first = choice("_" + ascii_letters)
#    return "".join([first] + choices("_" + ascii_letters + digits, k=k - 1))

_logger = logging.getLogger(__name__)


class CollisionDetected(TreeWalkerError):
    pass

class Randomizer:
    """
    Randomizer is just a base class to ensure we have the
    functions we need.

    length : Just gets saved into _length for use by the sub classes.
             It should determine the length of the string retruned.
    """
    def __init__(self, length=1):
        if length < 1:
            raise ValueError(f"{self.__class__.__name__} length needs to be a positive integer")
        self._length = length
        self.__init_length = length

    def bump_length(self, by=1):
        self._length += by

    def reset_length(self, new_length=None):
        if new_length is None:
            self._length = self.__init_length
        else:
            self._length = new_length

    def get_string(self, input_str):
        raise NotImplementedError()

    def get_next(self):
        raise NotImplementedError()


class PyRandom(Randomizer):
    """
    TODO : I don't think this is tested anywhere. Its not but its worked so far.
    """
    def __init__(self, seed_num=123, length=4):
        super().__init__(length=length)
        #self._seed = seed_num
        # seed(a=self._seed)

    def get_string(self, input_str):
        first = secrets.choice("_" + ascii_letters)
        return "".join(
            [first] + [secrets.choice("_" + ascii_letters + digits) for k in range(self._length-1)]
        )

    def get_next(self):
        return self.get_string()


    # TODO I think this could be replaced by just using the Python seed function
class Deterministic(Randomizer):
    """
    Deterministic will always produce the same string from another string.
    It does this by using a hashing function from hashlib. Pass in which
    function you want to use through level.

    Use the length variable to determine how long the generated string will be.

    Exceptions:
        AttributeError : Will be thrown if the level string you passed in does not exist in hashlib.
    """
    def __init__(self, length=1, level="sha1", prefix=""):
        super().__init__(length=length)
        self.hashfunc = getattr(hashlib, level)
        self.prefix = prefix

    def get_string(self, input_str: str):
        rng = Random(self.hashfunc((self.prefix+input_str).encode()).hexdigest())
        first = rng.choice("_" + ascii_letters)
        return "".join(
            [first] + rng.choices("_" + ascii_letters + digits, k=self._length - 1)
        )


class SymbolTable:
    # UNUSED : I don't think this is used.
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
        #names_size       (int): The constant size the name wants to be.
    """

    def __init__(self, randomizer, obfuscate_builtins=False, max_length=15):
        if not isinstance(randomizer, Randomizer):
            raise ValueError(f"randomizer is expected to be of type {Randomizer}")
        self.name_to_obfu = {}
        self.obfu_to_name = {}
        self.__current_namespace = ""
        #self.names_size = length
        self.randomizer = randomizer
        self.__builtins = set(dir(builtins))
        self.__obfuscate_builtins = obfuscate_builtins
        self.add_builtins(self.__obfuscate_builtins)
        self.__max_length = 15

    def clear(self):
        self.name_to_obfu = {}
        self.obfu_to_name = {}
        self.__current_namespace = ""
        # TODO This is kind of dumb, it might be faster to just have a builtins
        # dictionary that is what their result should be. Might be worth having
        # the imports in that too.
        if not self.__obfuscate_builtins: # TODO This looks like a bug
            _logger.debug("Adding builtins [%s]", self.__obfuscate_builtins)
            self.add_builtins(self.__obfuscate_builtins)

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

    @property
    def current_namespace(self) -> str:
       return self.__current_namespace

    @current_namespace.setter
    def current_namespace(self, newVal):
       self.__current_namespace = newVal

    def clear_namespace(self):
       self.__current_namespace = None

    def set_namespace_name(self, name: str) -> str:
        namespace = self.current_namespace
        if namespace is not None:
            self.current_namespace += "." + name
        else:
            self.current_namespace = name
        return namespace

    def generate_random_label(self, old_name) -> str:
        #if old_name in self.__builtins:
        #    import pudb ; pudb.set_trace()
        # BUG If the randomizer is Deterministic then there is a chance this will produce an infinite loop
        cnt = 0
        name = None
        lastname = None
        while name is None or name in self.obfu_to_name:
            name = self.randomizer.get_string(old_name)
            if cnt >= (self.__max_length - self.randomizer._length):
                _logger.error("Collision for [%s] tries, old_name [%s] matching to [%s] with structure of [%s].", cnt, old_name, name, self.obfu_to_name[old_name] if old_name in self.obfu_to_name else f"old_name not in obfu_to_name")
                # _logger.error("Tried over 100 times for new name, [%s] matching to [%s] will exit program now.", name, self.obfu_to_name[lastname])
                raise CollisionDetected("Collision for [%s] tries, old_name [%s] matching to [%s] with structure of [%s]." % (cnt, old_name,
                                                                                                                             self.obfu_to_name[name] if name in self.obfu_to_name else f"{name} is not in obfuscation symbol table",
                                                                                                                             self.obfu_to_name[old_name] if old_name in self.obfu_to_name else f"old_name not in obfu_to_name"))

                # raise CollisionDetected("Tried over 100 times for new name, [{}] matching to [{}].".format(name, self.obfu_to_name[lastname]))
            elif cnt == 1:
                self.randomizer.bump_length()
                # _logger.debug("Collision detected for name [%s] matching name in table [%s]", old_name, self.obfu_to_name[lastname] if lastname in self.obfu_to_name else f"lastname [{lastname}] not in obfu_to_name")
                # raise CollisionDetected("Tried over 1 time for new name, [{}] matching to [{}].".format(name, self.obfu_to_name[lastname] if lastname in self.obfu_to_name else f"lastname [{lastname}] not in obfu_to_name"))
            cnt += 1
            lastname = name
        if cnt > 0:
            self.randomizer.reset_length()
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
            self.generate_random_label(first_name),
            is_attribute,
            self.current_namespace,
        )
        return name

    def get_or_add_name(
        self, name: str, is_attribute: bool = False, obfuscate=True
    ) -> Identifier:
        if name in self.name_to_obfu:
            return self.name_to_obfu[name]
        return self.add_name(name, is_attribute, obfuscate)

    def add_name(
        self, name: str, is_attribute: bool = False, obfuscate=True
    ) -> Identifier:
        new_name = None
        # _logger.debug("Adding name [%s] should obfuscate [%s]", name, obfuscate)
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
        starmap(self.add_name, ((n, False, obfuscate) for n in names))

    def add_builtins(self, obfuscate=False):
        """
        This will add all the builtins to the names list. If you plan to not
        obfuscate builtins then you have to run this. Otherwise you'll end up
        with obfuscated builtin names
        """
        _logger.debug("add_builtins [%s]", obfuscate)
        self.add_names(set(dir(builtins)), obfuscate=obfuscate)

    def _add_attribute(self, name, parents):
        pass

    #    def attribute_to_getattr(self, node: Attribute):
    #        return Call(
    #            func=Name(id=self.get_or_add_name('getattr').obfuscation, ctx=Load()),
    #            args=[node.value, node.attr], keywords=[])
    #
    #    def process_attribute(self, node: Attribute):
    #        # TODO : I could definitely merge the creation of attributes with the flattening
    #        name = self.flatten_attribute(node)
    #        base = self.get_or_add_name(name[0])
    #        basename = base.name
    #        obfuname = base.obfuscation
    #        cnt = 1
    #        while len(name) > cnt:
    #            basename = basename + '.' + name[cnt]
    #            if basename in self:
    #                base = self.name_to_obfu[basename]
    #                obfuname = obfuname + '.' + base.obfuscation
    #            else:
    #                base = Identifier(basename, self.generate_random_label(), True, self.current_namespace)
    #                obfuname = obfuname + '.' + base.obfuscation
    #                base.obfuscation = obfuname
    #                self.add(base)
    #            cnt += 1
    #        return base.obfuscation
    #
    #
    #    def flatten_attribute(self, node: Attribute) -> List[str]:
    #        cur = node
    #        name = [cur.attr]
    #        cur = node.value
    #        while True:
    #            if isinstance(cur, Name):
    #                name.append(cur.id)
    #                break
    #            name.append(cur.attr)
    #            cur = cur.value
    #        return name[::-1]

    @staticmethod
    def obfuscate_names(names: List[str]) -> Dict[str, Identifier]:
        pass
