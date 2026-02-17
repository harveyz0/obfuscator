from dataclasses import fields, make_dataclass

from .treewalker import BaseTreeWalker


def get_config(operators: dict):
    """
    get_config will take a dictionary that is expected to be a valid operator. We expect the
    operator to have the :func:`get_default` in order to build out a dataclass.

    Arguments:
        operators: dict, str: :type that passes function operators.validate_operator:

    Return:
        dataclasses.dataclass
        We return the result from make_dataclass
    """
    fields = []
    for k, v in operators.items():
        default_type, default_field = v().get_default_dataclass()
        fields.append((k, default_type, default_field))
    return make_dataclass("Config", fields)


def get_default_config(operators: dict):
    return get_config(operators)()


def create_treewalker_from_config(cfg, operators):
    # import pudb

    # pudb.set_trace()
    walker = BaseTreeWalker()
    for f in fields(cfg):
        operators[f.name]().register_with_treewalker(walker, f.default)
        # walker.register_operator(operators[f.name](), f.default)
    return walker


"""
@dataclass
class Config:
    strings: strings.Operations = strings.get_default()
    names: names.Operations = names.get_default()


def get_default_config() -> Config:
    return Config()

def create_treewalker_from_config(cfg: Config):
    return BaseTreeWalker()

"""
