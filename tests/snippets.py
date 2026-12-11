# I took this code from Pythons source code, ~Lib/test/test_ast/snippets.py~

from json import dumps, loads

# {{{ JSON Configs
TEST_SEED = 123
TEST_HASH = "sha1"
TEST_PREFIX = ""
DEFAULT = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "NOOP",
    "randomizer": "DETERMINISTIC",
    "seed": "sha1",
    "mangle_attributes": False,
    "mangle_imports": False,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "NOOP",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": False,
    "integers": False,
    "floats": False
  }
    }, indent=2)

print(DEFAULT)
DO_ALL_HEX = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "HEX",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": False,
    "integers": False,
    "floats": False
  }})

DO_ALL = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "DELETE",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "DELETE",
    "strings": True,
    "integers": False,
    "floats": False
    }}
)
REMOVE_STRINGS = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "NOOP",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "DELETE",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "DELETE",
    "strings": True,
    "integers": False,
    "floats": False
    }})

HEX_STRINGS = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "HEX",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "DELETE",
    "strings": True,
    "integers": False,
    "floats": False
    }}
)
NONE_STRINGS = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "NOOP",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "NOOP",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": True,
    "integers": False,
    "floats": False
    }}
)
NONE_STRINGS_NAME_MANGLE = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "NOOP",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": True,
    "integers": False,
    "floats": False
    }}
)

NONE_STRINGS_NAME_MANGLE_DETERMINISTIC = dumps(
        {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "DETERMINISTIC",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "NOOP",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": True,
    "integers": False,
    "floats": False
    }}
)


NONE_STRINGS_NAME_MANGLE_RANDOM = dumps(
    {
  "obfuscator_operators_names": {
    "mangle_builtins": False,
    "operation": "MANGLE",
    "randomizer": "RANDOM",
    "seed": TEST_HASH,
    "mangle_attributes": True,
    "mangle_imports": True,
    "length": 4,
    "prefix": TEST_PREFIX
  },
  "obfuscator_operators_strings": "HEX",
  "obfuscator_operators_docstrings": {
    "operation": "NOOP"
  },
  "obfuscator_operators_expr": {
    "operation": "NOOP",
    "strings": False,
    "integers": False,
    "floats": False

}})

# }}}

# These tests are compiled through "exec"
# There should be at least one test per statement
exec_tests = [
    # Module docstring
    "'module docstring'",
    # FunctionDef
    "def f(): pass",
    # FunctionDef with docstring
    "def f(): 'function docstring'",
    # FunctionDef with arg
    "def f(a): pass",
    # FunctionDef with arg and default value
    "def f(a=0): pass",
    # FunctionDef with varargs
    "def f(*args): pass",
    # FunctionDef with varargs as TypeVarTuple
    "def f(*args: *Ts): pass",
    # FunctionDef with varargs as unpacked Tuple
    "def f(*args: *tuple[int, ...]): pass",
    # FunctionDef with varargs as unpacked Tuple *and* TypeVarTuple
    "def f(*args: *tuple[int, *Ts]): pass",
    # FunctionDef with kwargs
    "def f(**kwargs): pass",
    # FunctionDef with all kind of args and docstring
    "def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs): 'doc for f()'",
    # FunctionDef with type annotation on return involving unpacking
    "def f() -> tuple[*Ts]: pass",
    "def f() -> tuple[int, *Ts]: pass",
    "def f() -> tuple[int, *tuple[int, ...]]: pass",
    # ClassDef
    "class C:pass",
    # ClassDef with docstring
    "class C: 'docstring for class C'",
    # ClassDef, new style class
    "class C(object): pass",
    # Classdef with multiple bases
    "class C(A, B): pass",
    # Return
    "def f():return 1",
    "def f():return",
    # Delete
    "del v",
    # Assign
    "v = 1",
    "a,b = c",
    "(a,b) = c",
    "[a,b] = c",
    "a[b] = c",
    # AnnAssign with unpacked types
    "x: tuple[*Ts]",
    "x: tuple[int, *Ts]",
    "x: tuple[int, *tuple[str, ...]]",
    # AugAssign
    "v += 1",
    "v -= 1",
    "v *= 1",
    "v @= 1",
    "v /= 1",
    "v %= 1",
    "v **= 1",
    "v <<= 1",
    "v >>= 1",
    "v |= 1",
    "v ^= 1",
    "v &= 1",
    "v //= 1",
    # For
    "for v in v:pass",
    # For-Else
    "for v in v:\n  pass\nelse:\n  pass",
    # While
    "while v:pass",
    # While-Else
    "while v:\n  pass\nelse:\n  pass",
    # If-Elif-Else
    "if v:pass",
    "if a:\n  pass\nelif b:\n  pass",
    "if a:\n  pass\nelse:\n  pass",
    "if a:\n  pass\nelif b:\n  pass\nelse:\n  pass",
    "if a:\n  pass\nelif b:\n  pass\nelif b:\n  pass\nelif b:\n  pass\nelse:\n  pass",
    # With
    "with x: pass",
    "with x, y: pass",
    "with x as y: pass",
    "with x as y, z as q: pass",
    "with (x as y): pass",
    "with (x, y): pass",
    # Raise
    "raise",
    "raise Exception('string')",
    "raise Exception",
    "raise Exception('string') from None",
    # TryExcept
    "try:\n  pass\nexcept Exception:\n  pass",
    "try:\n  pass\nexcept Exception as exc:\n  pass",
    # TryFinally
    "try:\n  pass\nfinally:\n  pass",
    # TryStarExcept
    "try:\n  pass\nexcept* Exception:\n  pass",
    "try:\n  pass\nexcept* Exception as exc:\n  pass",
    # TryExceptFinallyElse
    "try:\n  pass\nexcept Exception:\n  pass\nelse:  pass\nfinally:\n  pass",
    "try:\n  pass\nexcept Exception as exc:\n  pass\nelse:  pass\nfinally:\n  pass",
    "try:\n  pass\nexcept* Exception as exc:\n  pass\nelse:  pass\nfinally:\n  pass",
    # Assert
    "assert v",
    # Assert with message
    "assert v, 'message'",
    # Import
    "import sys",
    "import foo as bar",
    # ImportFrom
    "from sys import x as y",
    "from sys import v",
    # Global
    "global v",
    # Expr
    "1",
    # Pass,
    "pass",
    # Break
    "for v in v:break",
    # Continue
    "for v in v:continue",
    # for statements with naked tuples (see http://bugs.python.org/issue6704)
    "for a,b in c: pass",
    "for (a,b) in c: pass",
    "for [a,b] in c: pass",
    # Multiline generator expression (test for .lineno & .col_offset)
    """(
    (
    Aa
    ,
       Bb
    )
    for
    Aa
    ,
    Bb in Cc
    )""",
    # dictcomp
    "{a : b for w in x for m in p if g}",
    # dictcomp with naked tuple
    "{a : b for v,w in x}",
    # setcomp
    "{r for l in x if g}",
    # setcomp with naked tuple
    "{r for l,m in x}",
    # AsyncFunctionDef
    "async def f():\n 'async function'\n await something()",
    # AsyncFor
    "async def f():\n async for e in i: 1\n else: 2",
    # AsyncWith
    "async def f():\n async with a as b: 1",
    # PEP 448: Additional Unpacking Generalizations
    "{**{1:2}, 2:3}",
    "{*{1, 2}, 3}",
    # Function with yield (from)
    "def f(): yield 1",
    "def f(): yield from []",
    # Asynchronous comprehensions
    "async def f():\n [i async for b in c]",
    # Decorated FunctionDef
    "@deco1\n@deco2()\n@deco3(1)\ndef f(): pass",
    # Decorated AsyncFunctionDef
    "@deco1\n@deco2()\n@deco3(1)\nasync def f(): pass",
    # Decorated ClassDef
    "@deco1\n@deco2()\n@deco3(1)\nclass C: pass",
    # Decorator with generator argument
    "@deco(a for a in b)\ndef f(): pass",
    # Decorator with attribute
    "@a.b.c\ndef f(): pass",
    # Simple assignment expression
    "(a := 1)",
    # Assignment expression in if statement
    "if a := foo(): pass",
    # Assignment expression in while
    "while a := foo(): pass",
    # Positional-only arguments
    "def f(a, /,): pass",
    "def f(a, /, c, d, e): pass",
    "def f(a, /, c, *, d, e): pass",
    "def f(a, /, c, *, d, e, **kwargs): pass",
    # Positional-only arguments with defaults
    "def f(a=1, /,): pass",
    "def f(a=1, /, b=2, c=4): pass",
    "def f(a=1, /, b=2, *, c=4): pass",
    "def f(a=1, /, b=2, *, c): pass",
    "def f(a=1, /, b=2, *, c=4, **kwargs): pass",
    "def f(a=1, /, b=2, *, c, **kwargs): pass",
    # Type aliases
    "type X = int",
    "type X[T] = int",
    "type X[T, *Ts, **P] = (T, Ts, P)",
    "type X[T: int, *Ts, **P] = (T, Ts, P)",
    "type X[T: (int, str), *Ts, **P] = (T, Ts, P)",
    "type X[T: int = 1, *Ts = 2, **P =3] = (T, Ts, P)",
    # Generic classes
    "class X[T]: pass",
    "class X[T, *Ts, **P]: pass",
    "class X[T: int, *Ts, **P]: pass",
    "class X[T: (int, str), *Ts, **P]: pass",
    "class X[T: int = 1, *Ts = 2, **P = 3]: pass",
    # Generic functions
    "def f[T](): pass",
    "def f[T, *Ts, **P](): pass",
    "def f[T: int, *Ts, **P](): pass",
    "def f[T: (int, str), *Ts, **P](): pass",
    "def f[T: int = 1, *Ts = 2, **P = 3](): pass",
    # Match
    "match x:\n\tcase 1:\n\t\tpass",
    # Match with _
    "match x:\n\tcase 1:\n\t\tpass\n\tcase _:\n\t\tpass",
]

# These are compiled through "single"
# because of overlap with "eval", it just tests what
# can't be tested with "eval"
single_tests = ["1+2"]

# These are compiled through "eval"
# It should test all expressions
eval_tests = [
    # Constant(value=None)
    "None",
    # True
    "True",
    # False
    "False",
    # BoolOp
    "a and b",
    "a or b",
    # BinOp
    "a + b",
    "a - b",
    "a * b",
    "a / b",
    "a @ b",
    "a // b",
    "a ** b",
    "a % b",
    "a >> b",
    "a << b",
    "a ^ b",
    "a | b",
    "a & b",
    # UnaryOp
    "not v",
    "+v",
    "-v",
    "~v",
    # Lambda
    "lambda:None",
    # Dict
    "{ 1:2 }",
    # Empty dict
    "{}",
    # Set
    "{None,}",
    # Multiline dict (test for .lineno & .col_offset)
    """{
      1
        :
          2
     }""",
    # Multiline list
    """[
      1
       ,
        1
     ]""",
    # Multiline tuple
    """(
      1
       ,
     )""",
    # Multiline set
    """{
      1
       ,
        1
     }""",
    # ListComp
    "[a for b in c if d]",
    # GeneratorExp
    "(a for b in c if d)",
    # SetComp
    "{a for b in c if d}",
    # DictComp
    "{k: v for k, v in c if d}",
    # Comprehensions with multiple for targets
    "[(a,b) for a,b in c]",
    "[(a,b) for (a,b) in c]",
    "[(a,b) for [a,b] in c]",
    "{(a,b) for a,b in c}",
    "{(a,b) for (a,b) in c}",
    "{(a,b) for [a,b] in c}",
    "((a,b) for a,b in c)",
    "((a,b) for (a,b) in c)",
    "((a,b) for [a,b] in c)",
    # Async comprehensions - async comprehensions can't work outside an asynchronous function
    #
    # Yield - yield expressions can't work outside a function
    #
    # Compare
    "1 < 2 < 3",
    "a == b",
    "a <= b",
    "a >= b",
    "a != b",
    "a is b",
    "a is not b",
    "a in b",
    "a not in b",
    # Call without argument
    "f()",
    # Call
    "f(1,2,c=3,*d,**e)",
    # Call with multi-character starred
    "f(*[0, 1])",
    # Call with a generator argument
    "f(a for a in b)",
    # Constant(value=int())
    "10",
    # Complex num
    "1j",
    # Constant(value=str())
    "'string'",
    # Attribute
    "a.b",
    # Subscript
    "a[b:c]",
    # Name
    "v",
    # List
    "[1,2,3]",
    # Empty list
    "[]",
    # Tuple
    "1,2,3",
    # Tuple
    "(1,2,3)",
    # Empty tuple
    "()",
    # Combination
    "a.b.c.d(a.b[1:2])",
    # Slice
    "[5][1:]",
    "[5][:1]",
    "[5][::1]",
    "[5][1:1:1]",
    # IfExp
    "foo() if x else bar()",
    # JoinedStr and FormattedValue
    "f'{a}'",
    "f'{a:.2f}'",
    "f'{a!r}'",
    "f'foo({a})'",
    # TemplateStr and Interpolation
    "t'{a}'",
    "t'{a:.2f}'",
    "t'{a!r}'",
    "t'{a!r:.2f}'",
    "t'foo({a})'",
]

joinedstr = [
    # JoinedStr and FormattedValue
    # FormattedValue(value=Call(func=Name(id='foo', ctx=Load()), args=[Name(id='a', ctx=Load())]), conversion=-1, format_spec=JoinedStr(values=[Constant(value='.2f')]))
    "f'do this other foo {foo(a):.2f}'",
    "f'{a}'",
    "f'{a:.2f}'",
    "f'{a!r}'",
    "f'foo({a})'",
    "f'some fun {foo(a)}'",
]

REMOVE_STRINGS_JOINED_STR_ANSWERS = [
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
]

templatestr = [
    "t'{a:.2f}in template str{b}'",
    "t'{a:.2f}'",
    "t'{a!r}'",
    "t'{a!r:.2f}'",
    "t'foo({a})'",
]
REMOVE_STRINGS_TEMPLATE_STR_ANSWERS = ['""""""' * len(templatestr)]


string_test_data = [
    # Module docstring
    "'module docstring'",
    # FunctionDef with docstring
    "def f(): 'function docstring'",
    # FunctionDef with all kind of args and docstring
        "def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs): 'doc for f()'",
    # ClassDef with docstring
    "class C: 'docstring for class C'",
    "raise Exception('string') from None",
    "f'do this other foo {foo(a):.2f}'",
    "f'{a}'",
    "f'{a:.2f}'",
    "f'{a!r}'",
    "f'foo({a})'",
    "f'some fun {foo(a)}'",
    "t'{a:.2f}in template str{b}'",
    "t'{a:.2f}'",
    "t'{a!r}'",
    "t'{a!r:.2f}'",
    "t'foo({a})'",
]
def DELETE_STRINGS_ANSWERS():
    return zip(string_test_data, [
    # Module docstring
    '""""""',
    # FunctionDef with docstring
    'def f():\n    """"""',
    # FunctionDef with all kind of args and docstring
        'def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs):\n    """"""',
    # ClassDef with docstring
    'class C:\n    """"""',
    "raise Exception('') from None",
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
    '""""""',
])
# Hex Test Data {{{

hex_test_data = [
    # Module docstring
    "'module docstring'",
    # FunctionDef with docstring
    "def f(): 'function docstring'",
    # FunctionDef with all kind of args and docstring
        "def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs): 'doc for f()'",
    # ClassDef with docstring
    "class C: 'docstring for class C'",
    "raise Exception('string') from None",
    "f'do this other foo {foo(a):.2f}'",
    "f'{a}'",
    "f'{a:.2f}'",
    "f'{a!r}'",
    "f'foo({a})'",
    "f'some fun {foo(a)}'",
    ]


def HEX_TEST_ANSWERS():
    return zip(hex_test_data, [
'f"{bytes.fromhex(\'6d6f64756c6520646f63737472696e67\').decode()}"',
'def f():\n    f"{bytes.fromhex(\'66756e6374696f6e20646f63737472696e67\').decode()}"',
'def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs):\n    f"{bytes.fromhex(\'646f6320666f7220662829\').decode()}"',
'class C:\n    f"{bytes.fromhex(\'646f63737472696e6720666f7220636c6173732043\').decode()}"',
'raise Exception(f"{bytes.fromhex(\'737472696e67\').decode()}") from None',
'f"{bytes.fromhex(\'646f2074686973206f7468657220666f6f20\').decode()}" + f"{foo(a):{bytes.fromhex(\'2e3266\').decode()}}"',
"f'{a}'",
'f"{a:{bytes.fromhex(\'2e3266\').decode()}}"',
"f'{a!r}'",
'f"{bytes.fromhex(\'666f6f28\').decode()}" + f\'{a}\' + f"{bytes.fromhex(\'29\').decode()}"',
'f"{bytes.fromhex(\'736f6d652066756e20\').decode()}" + f\'{foo(a)}\'',
])

# }}}
NAMES = [
    # This should be the data for the name mangler
    # in the form of [unmodified, expected_managled]
    # Name
    ["v", "Ty9i"],
    # FunctionDef
    ["def f(): pass", "def eHNT():\n    pass"],
    # FunctionDef with docstring
    ["def f(): 'function docstring'", 'def eHNT():\n    """function docstring"""'],
    # FunctionDef with arg
    ["def f(a): pass", "def eHNT(jzdc):\n    pass"],
    # FunctionDef with arg and default value
    ["def f(a=0): pass", "def eHNT(jzdc=0):\n    pass"],
    # FunctionDef with varargs
    ["def f(*args): pass", "def eHNT(*qIxc):\n    pass"],
    # FunctionDef with varargs as TypeVarTuple
    ["def f(*args: *Ts): pass", "def eHNT(*qIxc: *Ts):\n    pass"],
    # FunctionDef with varargs as unpacked Tuple
    [
        "def f(*args: *tuple[int, ...]): pass",
        "def eHNT(*qIxc: *tuple[int, ...]):\n    pass",
    ],
    # FunctionDef with varargs as unpacked Tuple *and* TypeVarTuple
    [
        "def f(*args: *tuple[int, *Ts]): pass",
        "def eHNT(*qIxc: *tuple[int, *Ts]):\n    pass",
    ],
    # FunctionDef with kwargs
    ["def f(**kwargs): pass", "def eHNT(**B2fa):\n    pass"],
    # FunctionDef with all kind of args and docstring
    [
        "def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs): 'doc for f()'",
        'def eHNT(jzdc, Fg_i=1, Z9rn=None, Csk6=[], tTpl={}, *qIxc, eHNT=42, **B2fa):\n    """doc for f()"""',
    ],
    # FunctionDef with type annotation on return involving unpacking
    ["def f() -> tuple[*Ts]: pass", "def eHNT() -> tuple[*Q6gh,]:\n    pass"],
    ["def f() -> tuple[int, *Ts]: pass", "def eHNT() -> tuple[int, *Q6gh]:\n    pass"],
    [
        "def f() -> tuple[int, *tuple[int, ...]]: pass",
        "def eHNT() -> tuple[int, *tuple[int, ...]]:\n    pass",
    ],
]

NAMES_TEST_DATA = ['v',
'def f(): pass',
"def f(): 'function docstring'",
'def f(a): pass',
'def f(a=0): pass',
'def f(*args): pass',
'def f(*args: *Ts): pass',
'def f(*args: *tuple[int, ...]): pass',
'def f(*args: *tuple[int, *Ts]): pass',
'def f(**kwargs): pass',
"def f(a, b=1, c=None, d=[], e={}, *args, f=42, **kwargs): 'doc for f()'",
'def f() -> tuple[*Ts]: pass',
'def f() -> tuple[int, *Ts]: pass',
'def f() -> tuple[int, *tuple[int, ...]]: pass',
]
def NAMES_ANSWERS():
    return zip(NAMES_TEST_DATA, [
'Ty9i',
'def eHNT():\n    pass',
'def eHNT():\n    """function docstring"""',
'def eHNT(jzdc):\n    pass',
'def eHNT(jzdc=0):\n    pass',
'def eHNT(*qIxc):\n    pass',
'def eHNT(*qIxc: *Ts):\n    pass',
'def eHNT(*qIxc: *tuple[int, ...]):\n    pass',
'def eHNT(*qIxc: *tuple[int, *Ts]):\n    pass',
'def eHNT(**B2fa):\n    pass',
'def eHNT(jzdc, Fg_i=1, Z9rn=None, Csk6=[], tTpl={}, *qIxc, eHNT=42, **B2fa):\n    """doc for f()"""',
'def eHNT() -> tuple[*Q6gh,]:\n    pass',
'def eHNT() -> tuple[int, *Q6gh]:\n    pass',
'def eHNT() -> tuple[int, *tuple[int, ...]]:\n    pass',
])

ATTRIBUTES = [
    # Attribute
    "a.b.c",
    # Attribute
    "a.b",
    # Decorator with attribute
    "@a.b.c\ndef f(): pass",
]

ATTRIBUTES_NOTHING = [
    # Attribute
    "a.b.c",
    # Attribute
    "a.b",
    # Decorator with attribute
    "@a.b.c\ndef f(): pass",
]

ATTRIBUTES_DETERMINISTIC_ANSWERS = [
    "getattr(getattr(jzdc, 'b'), 'c')",
    "getattr(jzdc, 'b')",
    "@getattr(getattr(jzdc, 'b'), 'c')\ndef eHNT():\n    pass",
]
ATTRIBUTES_NOTHING_ANSWERS = [
    "a.b.c",
    "a.b",
    "@a.b.c\ndef f():\n    pass",
]

test_func = [
    """
def toeplitz_multiplication(u, c, r=None):
    n = len(u)
    if r is None:
        r = c
    u1 = zeros((2*n))
    u1[0:n] = u

    c = np.concatenate((c, [0], r[-1:0:-1]))

    y1 = circulant_multiplication(u1, c)

    return y1[0:n]
""",
    '''
def factorial(n: int) -> int:
    """
    Calculates the factorial of a non-negative integer.

    The factorial of a number n is the product of all positive integers less than
    or equal to n. It is represented by the symbol n!.
    For example, 5! = 5 * 4 * 3 * 2 * 1 = 120.

    Args:
        n: A non-negative integer.

    Returns:
        The factorial of n.

    Raises:
        ValueError: If n is a negative number.
        TypeError: If n is not an integer.
    """
    if not isinstance(n, int):
        raise TypeError('Factorial is only defined for integers.')
    if n < 0:
        raise ValueError('Factorial is not defined for negative numbers.')
    if n == 0:
        return 1
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

''',
]
