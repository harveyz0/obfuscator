from ast import ExceptHandler, NodeTransformer
from typing import Any


def zero_ExcetHandler(transformer: NodeTransformer, node: ExceptHandler) -> Any:
    return transformer.generic_visit(node)


def mangle_name(transformer: NodeTransformer, node) -> Any:
    if hasattr(node, "name") and not hasattr(node, "id"):  # an ExceptHandler node
        node.name = "boobs"
    elif hasattr(node, "id"):
        node.id = "tits"
    return node


def mangle_name(node, attr_name="name"):
    # TODO : change the name

    return node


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
"""
