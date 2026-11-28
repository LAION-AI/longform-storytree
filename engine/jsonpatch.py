"""RFC 6902 JSON Patch + RFC 6901 JSON Pointer (stdlib only).

Adapted from LAION-AI/storytree (`narrativeforge/jsonpatch.py`) with extended
allowlists for Long-Form StoryTree W/M/N fields (such as `nested_path`).
"""

from __future__ import annotations

import copy
import json
from typing import Any

__all__ = [
    "JsonPatchError",
    "escape_token",
    "unescape_token",
    "parse_pointer",
    "format_pointer",
    "resolve",
    "exists",
    "apply_patch",
    "apply_best_effort",
    "diff",
    "assert_no_arrays",
]


class JsonPatchError(Exception):
    """Raised when a pointer does not resolve or an op cannot be applied."""


def escape_token(token: str) -> str:
    return token.replace("~", "~0").replace("/", "~1")


def unescape_token(token: str) -> str:
    return token.replace("~1", "/").replace("~0", "~")


def parse_pointer(pointer: str) -> list[str]:
    if pointer == "":
        return []
    if not pointer.startswith("/"):
        raise JsonPatchError(f"pointer must be empty or start with '/': {pointer!r}")
    return [unescape_token(t) for t in pointer.split("/")[1:]]


def format_pointer(tokens: list[str]) -> str:
    return "".join("/" + escape_token(str(t)) for t in tokens)


def _descend(doc: Any, token: str, pointer: str) -> Any:
    if isinstance(doc, dict):
        if token not in doc:
            raise JsonPatchError(f"missing key {token!r} while resolving {pointer!r}")
        return doc[token]
    if isinstance(doc, list):
        if token == "-":
            raise JsonPatchError(f"'-' is not resolvable for reads: {pointer!r}")
        try:
            idx = int(token)
        except ValueError:
            raise JsonPatchError(f"array index {token!r} is not an integer in {pointer!r}") from None
        if idx < 0 or idx >= len(doc):
            raise JsonPatchError(f"array index {idx} out of range in {pointer!r}")
        return doc[idx]
    raise JsonPatchError(f"cannot descend into {type(doc).__name__} at {token!r} in {pointer!r}")


def resolve(doc: Any, pointer: str) -> Any:
    node = doc
    for token in parse_pointer(pointer):
        node = _descend(node, token, pointer)
    return node


def exists(doc: Any, pointer: str) -> bool:
    try:
        resolve(doc, pointer)
        return True
    except JsonPatchError:
        return False


def _split_parent(doc: Any, pointer: str, *, create_missing: bool = False) -> tuple[Any, str]:
    tokens = parse_pointer(pointer)
    if not tokens:
        raise JsonPatchError("cannot address the document root with this operation")
    node = doc
    for i, token in enumerate(tokens[:-1]):
        if create_missing and isinstance(node, dict) and token not in node:
            nxt = tokens[i + 1]
            if nxt == "-" or nxt.lstrip("-").isdigit():
                raise JsonPatchError(
                    f"refusing to auto-create container for array index {nxt!r} in {pointer!r}"
                )
            node[token] = {}
        node = _descend(node, token, pointer)
    return node, tokens[-1]


def _op_add(doc: Any, path: str, value: Any, *, lenient: bool = False) -> None:
    parent, token = _split_parent(doc, path, create_missing=lenient)
    if isinstance(parent, dict):
        parent[token] = copy.deepcopy(value)
    elif isinstance(parent, list):
        if token == "-":
            parent.append(copy.deepcopy(value))
        else:
            try:
                idx = int(token)
            except ValueError:
                raise JsonPatchError(f"bad array index {token!r} in add {path!r}") from None
            if idx < 0 or idx > len(parent):
                raise JsonPatchError(f"add index {idx} out of range in {path!r}")
            parent.insert(idx, copy.deepcopy(value))
    else:
        raise JsonPatchError(f"cannot add into {type(parent).__name__} at {path!r}")


def _op_remove(doc: Any, path: str) -> Any:
    parent, token = _split_parent(doc, path)
    if isinstance(parent, dict):
        if token not in parent:
            raise JsonPatchError(f"remove: missing key {token!r} at {path!r}")
        return parent.pop(token)
    if isinstance(parent, list):
        try:
            idx = int(token)
        except ValueError:
            raise JsonPatchError(f"bad array index {token!r} in remove {path!r}") from None
        if idx < 0 or idx >= len(parent):
            raise JsonPatchError(f"remove index {idx} out of range in {path!r}")
        return parent.pop(idx)
    raise JsonPatchError(f"cannot remove from {type(parent).__name__} at {path!r}")


def _op_replace(doc: Any, path: str, value: Any, *, lenient: bool = False) -> None:
    parent, token = _split_parent(doc, path, create_missing=lenient)
    if isinstance(parent, dict):
        if token not in parent and not lenient:
            raise JsonPatchError(f"replace: {path!r} does not exist (use 'add' to create it)")
        parent[token] = copy.deepcopy(value)
    elif isinstance(parent, list):
        try:
            idx = int(token)
        except ValueError:
            raise JsonPatchError(f"bad array index {token!r} in replace {path!r}") from None
        if idx < 0 or idx >= len(parent):
            raise JsonPatchError(f"replace index {idx} out of range in {path!r}")
        parent[idx] = copy.deepcopy(value)
    else:
        raise JsonPatchError(f"cannot replace inside {type(parent).__name__} at {path!r}")


def _apply_one(target: Any, op: dict, *, lenient: bool = False) -> None:
    kind = op.get("op")
    path = op.get("path")
    if kind is None or path is None:
        raise JsonPatchError("op requires 'op' and 'path'")
    if kind == "add":
        if "value" not in op:
            raise JsonPatchError("'add' requires 'value'")
        _op_add(target, path, op["value"], lenient=lenient)
    elif kind == "remove":
        _op_remove(target, path)
    elif kind == "replace":
        if "value" not in op:
            raise JsonPatchError("'replace' requires 'value'")
        _op_replace(target, path, op["value"], lenient=lenient)
    elif kind == "move":
        frm = op.get("from")
        if frm is None:
            raise JsonPatchError("'move' requires 'from'")
        if path == frm:
            return
        if path.startswith(frm.rstrip("/") + "/"):
            raise JsonPatchError("'move' cannot relocate a node into its own subtree")
        value = _op_remove(target, frm)
        _op_add(target, path, value, lenient=lenient)
    elif kind == "copy":
        frm = op.get("from")
        if frm is None:
            raise JsonPatchError("'copy' requires 'from'")
        _op_add(target, path, copy.deepcopy(resolve(target, frm)), lenient=lenient)
    elif kind == "test":
        if "value" not in op:
            raise JsonPatchError("'test' requires 'value'")
        actual = resolve(target, path)
        if actual != op["value"]:
            raise JsonPatchError(
                f"test failed: expected {json.dumps(op['value'])}, found {json.dumps(actual)}"
            )
    else:
        raise JsonPatchError(f"unknown op {kind!r}")


def apply_patch(
    doc: Any,
    ops: list[dict],
    *,
    in_place: bool = False,
    lenient: bool = False,
) -> Any:
    """Apply an RFC 6902 patch atomically (strict by default for folds)."""
    target = doc if in_place else copy.deepcopy(doc)
    for i, op in enumerate(ops):
        try:
            _apply_one(target, op, lenient=lenient)
        except JsonPatchError as exc:
            raise JsonPatchError(f"op[{i}] ({op.get('op')} {op.get('path')}): {exc}") from None
    return target


def apply_best_effort(doc: Any, ops: list[dict], *, lenient: bool = True) -> tuple[Any, list[str]]:
    """Apply each op independently for repair loops; collect failures."""
    target = copy.deepcopy(doc)
    failures: list[str] = []
    for i, op in enumerate(ops):
        try:
            _apply_one(target, op, lenient=lenient)
        except JsonPatchError as exc:
            failures.append(f"op[{i}] ({op.get('op')} {op.get('path')}): {exc}")
    return target, failures


def diff(a: Any, b: Any, path: str = "") -> list[dict]:
    ops: list[dict] = []
    if isinstance(a, dict) and isinstance(b, dict):
        for key in a:
            child = f"{path}/{escape_token(key)}"
            if key not in b:
                ops.append({"op": "remove", "path": child})
            else:
                ops.extend(diff(a[key], b[key], child))
        for key in b:
            if key not in a:
                ops.append({"op": "add", "path": f"{path}/{escape_token(key)}", "value": b[key]})
        return ops
    if a != b:
        ops.append({"op": "replace", "path": path or "", "value": b})
    return ops


ARRAY_ALLOWLIST_SUFFIXES = (
    "/aliases",
    "/tags",
    "/domain",
    "/range",
    "/members_order",
    "/nested_path",
    "/notify_agents",
)


def assert_no_arrays(
    doc: Any,
    path: str = "",
    *,
    allow: tuple[str, ...] = ARRAY_ALLOWLIST_SUFFIXES,
) -> list[str]:
    """Return pointers of every disallowed array found in a patchable subtree."""
    found: list[str] = []
    if isinstance(doc, list):
        if not path.endswith(allow):
            found.append(path or "/")
        return found
    if isinstance(doc, dict):
        for key, value in doc.items():
            found.extend(assert_no_arrays(value, f"{path}/{escape_token(key)}", allow=allow))
    return found
