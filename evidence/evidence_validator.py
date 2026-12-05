"""Validate OpenGrace P3 records offline against the draft schema bundle."""

import argparse
import json
import re
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator
from yaml.tokens import AliasToken, AnchorToken, TagToken


class Loader(yaml.SafeLoader):
    """Strict mapping keys and YAML 1.2 core scalar resolution."""

    yaml_implicit_resolvers = {}


for tag, expression, chars in (
    ("null", r"^(?:null|Null|NULL|~|)$", "~nN"),
    ("bool", r"^(?:true|True|TRUE|false|False|FALSE)$", "tTfF"),
    ("int", r"^[-+]?(?:[0-9]+|0o[0-7]+|0x[0-9a-fA-F]+)$", "-+0123456789"),
    ("float", r"^[-+]?(?:[0-9]+\.[0-9]*|\.[0-9]+|[0-9]+[eE][-+]?[0-9]+|[0-9]+\.[0-9]*[eE][-+]?[0-9]+)$", "-+.0123456789"),
):
    Loader.add_implicit_resolver("tag:yaml.org,2002:" + tag, re.compile(expression), list(chars))
Loader.add_implicit_resolver("tag:yaml.org,2002:null", re.compile(r"^$"), [""])


def integer(loader, node):
    value = loader.construct_scalar(node)
    unsigned = value.lstrip("+-")
    base = 8 if unsigned.startswith("0o") else 16 if unsigned.startswith("0x") else 10
    return int(value, base)


def mapping(loader, node):
    result = {}
    for key_node, value_node in node.value:
        key = loader.construct_object(key_node)
        if not isinstance(key, str) or key in result or key == "<<":
            raise ValueError(f"Invalid or duplicate key: {key!r}")
        result[key] = loader.construct_object(value_node)
    return result


Loader.add_constructor("tag:yaml.org,2002:int", integer)
Loader.add_constructor(yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, mapping)


def load_document(source):
    if any(isinstance(token, (AliasToken, AnchorToken, TagToken)) for token in yaml.scan(source)):
        raise ValueError("YAML aliases, anchors and tags are prohibited")
    return yaml.load(source, Loader=Loader)


def record_errors(bundle, form, source):
    definition = bundle["forms"][form]
    if len(source.encode("utf-8")) > definition["max_bytes"]:
        return ["Document exceeds maximum UTF-8 size"]
    return schema_errors(definition, load_document(source))


def schema_errors(definition, record):
    validator = Draft202012Validator(definition["schema"])
    return [
        f"{error.json_path}: {error.message}"
        for error in validator.iter_errors(record)
    ]

