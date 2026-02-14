from ast import Attribute, Call, Constant, Load, Name, NodeTransformer
from base64 import b85decode, b85encode


def init_string_obfuscation(self) -> str:
    self.source = "from base64 import b85decode\n" + self.source
    return self.source


def same_string(transformer: NodeTransformer, node: Constant):
    """
    Do nothing just return the string we got.
    """
    return transformer.generic_visit(node)


def one_string(transformer: NodeTransformer, node: Constant) -> Any:
    """
    Encode all strings into base 85. This would require us to add the import to the top of the
        source tree.
    """

    encoded = b85encode(node.value.encode())
    return Call(
        func=Attribute(
            value=Call(
                func=Name(id="b85decode", ctx=Load()),
                args=[Constant(value=encoded)],
                keywords=[],
            ),
            attr="decode",
            ctx=Load(),
        ),
        args=[],
        keywords=[],
    )


def delete_string(transformer: NodeTransformer, node: Constant) -> Any:
    node.value = ""
    return transformer.generic_visit(node)
