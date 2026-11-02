"""Runs the small pieces of Python the agent writes: a feature `def feature(row)` or a rule
`def rule(row)`, called once per row. `row` is a dict of that row's allowed columns.

The code runs in a separate process that is stopped after a time limit. It can't import anything,
open files or reach the network: only a short list of built-ins plus math, re and statistics. This
keeps a mistake (or a stray instruction) in agent-written code from touching this computer. It is
not a hardened sandbox, so only run agents you trust on data you don't mind them reading.
"""
import ast
import builtins
import math
import multiprocessing as mp
import re
import statistics
import time

FORBIDDEN = {
    "open", "exec", "eval", "compile", "__import__", "globals", "locals", "vars", "getattr", "setattr",
    "delattr", "input", "breakpoint", "exit", "quit", "help", "memoryview", "type", "object", "super",
    "classmethod", "staticmethod", "property", "dir", "id", "hash",
}
BUILTINS = {
    name: getattr(builtins, name)
    for name in (
        "abs", "all", "any", "bool", "dict", "enumerate", "filter", "float", "int", "len", "list", "map",
        "max", "min", "range", "round", "set", "sorted", "str", "sum", "tuple", "zip", "isinstance",
        "reversed", "frozenset", "divmod", "pow", "ValueError", "TypeError", "ZeroDivisionError",
        "KeyError", "IndexError", "Exception",
    )
}
MODULES = {"math": math, "re": re, "statistics": statistics}


def check(code, func):
    """None if the code is acceptable, else the reason it isn't."""
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return f"syntax error: {e}"
    for node in ast.walk(tree):
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            return "imports aren't allowed; math, re and statistics are already available"
        if isinstance(node, (ast.Global, ast.Nonlocal)):
            return "global and nonlocal aren't allowed"
        if isinstance(node, ast.Attribute) and node.attr.startswith("_"):
            return f"names starting with _ aren't allowed ({node.attr})"
        if isinstance(node, ast.Name) and (node.id in FORBIDDEN or node.id.startswith("__")):
            return f"{node.id} isn't allowed"
    if not any(isinstance(n, ast.FunctionDef) and n.name == func for n in tree.body):
        return f"the code must define `def {func}(row):`"
    return None


def columns_read(code, func):
    """The column names `func` in `code` reads from its row argument, when it reads them only as
    row.get('name') or row['name'] with the name written out. None when it uses the row any other way
    (passes it on, loops over it, builds a name), so every column is needed."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return None
    fn = next((n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == func), None)
    if fn is None or not fn.args.args:
        return None
    param = fn.args.args[0].arg
    names, plain = set(), set()
    for node in ast.walk(fn):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr == "get" \
                and isinstance(node.func.value, ast.Name) and node.func.value.id == param:
            if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
                names.add(node.args[0].value)
                plain.add(id(node.func.value))
            else:
                return None
        elif isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id == param:
            if isinstance(node.slice, ast.Constant) and isinstance(node.slice.value, str):
                names.add(node.slice.value)
                plain.add(id(node.value))
            else:
                return None
    for node in ast.walk(fn):
        if isinstance(node, ast.Name) and node.id == param and id(node) not in plain:
            return None
    return sorted(names)


def _worker(code, func, rows, conn):
    namespace = {"__builtins__": BUILTINS, **MODULES}
    try:
        exec(compile(code, "<agent>", "exec"), namespace)
        fn = namespace[func]
    except Exception as e:  # noqa: BLE001 - reported back to the agent
        conn.send(("error", f"{type(e).__name__}: {e}"))
        return
    values, errors, first = [], 0, None
    for row in rows:
        try:
            values.append(fn(row))
        except Exception as e:  # noqa: BLE001 - counted, first one reported
            values.append(None)
            errors += 1
            first = first or f"{type(e).__name__}: {e}"
    conn.send(("ok", (values, errors, first)))


def run(code, func, rows, timeout_s=None):
    """Run `func` from `code` on every row. Returns (values, problem): values is None when the code
    couldn't run; problem says why, or how many rows raised an error. The time limit grows with the
    number of rows: 30 s plus 1 s per 5,000 rows."""
    timeout_s = timeout_s or 30 + len(rows) // 5000
    reason = check(code, func)
    if reason:
        return None, reason
    parent, child = mp.Pipe(duplex=False)
    proc = mp.get_context("spawn").Process(target=_worker, args=(code, func, rows, child), daemon=True)
    proc.start()
    child.close()
    deadline = time.time() + timeout_s
    while not parent.poll(0.2):
        if not proc.is_alive() and not parent.poll(0):
            return None, f"the process running the code stopped without answering (exit code {proc.exitcode})"
        if time.time() > deadline:
            proc.terminate()
            return None, f"stopped after {timeout_s} s; the code is too slow or never finishes"
    status, payload = parent.recv()
    proc.join(5)
    if status == "error":
        return None, payload
    values, errors, first = payload
    problem = f"{errors} of {len(rows)} rows raised an error, e.g. {first}" if errors else None
    if errors > 0.05 * max(1, len(rows)):
        return None, problem
    return values, problem
