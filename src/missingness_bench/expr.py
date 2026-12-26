"""Whitelisted expressions for constraints, queries and conditional answers."""

import ast
from collections.abc import Callable, Mapping
from typing import Any

MAX_LENGTH = 1000
_NO_BUILTINS: dict[str, Any] = {"__builtins__": {}}

_ARITHMETIC = (
    ast.Expression, ast.BinOp, ast.Add, ast.Sub, ast.Mult,
    ast.UnaryOp, ast.USub, ast.Constant, ast.Name, ast.Load,
)
_LOGIC = (
    ast.BoolOp, ast.And, ast.Or, ast.Not, ast.Compare,
    ast.Eq, ast.NotEq, ast.Lt, ast.LtE, ast.Gt, ast.GtE,
)


class ExpressionError(ValueError):
    """The text is not an allowed expression."""


class Expression:
    def __init__(self, source: str, *, arithmetic_only: bool = False):
        if len(source) > MAX_LENGTH:
            raise ExpressionError("expression is too long")
        try:
            tree = ast.parse(source.strip(), mode="eval")
        except (SyntaxError, ValueError, RecursionError, MemoryError) as error:
            raise ExpressionError(f"cannot parse {source!r}") from error
        allowed = _ARITHMETIC if arithmetic_only else _ARITHMETIC + _LOGIC
        constants = (int, float) if arithmetic_only else (int, float, str)
        for node in ast.walk(tree):
            if not isinstance(node, allowed):
                raise ExpressionError(f"{type(node).__name__} is not allowed in {source!r}")
            if isinstance(node, ast.Constant) and (
                isinstance(node.value, bool) or not isinstance(node.value, constants)
            ):
                raise ExpressionError(f"constant {node.value!r} is not allowed")
        self.source = source
        self.names = frozenset(n.id for n in ast.walk(tree) if isinstance(n, ast.Name))
        self.constants = tuple(n.value for n in ast.walk(tree) if isinstance(n, ast.Constant))
        # Only whitelisted nodes reach compile(): no calls, attributes or subscripts.
        code = compile(tree, "<expression>", "eval")
        self._run: Callable[[Mapping[str, Any]], Any] = lambda world: eval(
            code, _NO_BUILTINS, world
        )

    def __call__(self, world: Mapping[str, Any]) -> Any:
        return self._run(world)
