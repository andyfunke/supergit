"""Supergit 1.0. Structural evidence for a single Python source per epoch."""
import ast
import hashlib
from argparse import Namespace
from collections import defaultdict, deque

from .hashing import identifier, parse, revision

FORMAT = "supergit/v1"


def verify(snapshot, expected):
    if snapshot.get("format") != FORMAT or revision(snapshot) != expected:
        raise ValueError("Wrong epoch format or digest")
    return snapshot


def symbols(source):
    """Index lexical names and replayable AST field paths without importing code."""
    found = defaultdict(list)

    def visit(node, scope, path):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            scope = scope + [node.name]
            found[".".join(scope)].append(dict(
                path=path, kind=type(node).__name__,
                span=[node.lineno, node.col_offset, node.end_lineno, node.end_col_offset],
                tree=ast.dump(node, include_attributes=False)))
        for field, value in ast.iter_fields(node):
            if isinstance(value, ast.AST):
                visit(value, scope, path + [field])
            elif isinstance(value, list):
                for i, child in enumerate(value):
                    if isinstance(child, ast.AST):
                        visit(child, scope, path + [field, i])

    visit(ast.parse(source, type_comments=True), [], [])
    return found


def affected(previous, current, seeds):
    readers = defaultdict(set)
    for states in (previous, current):
        for name, state in states.items():
            for dependency in state["requires"]:
                readers[dependency].add(name)
    seen = set(seeds)
    queue = deque(seen)
    while queue:
        for reader in readers[queue.popleft()]:
            if reader not in seen:
                seen.add(reader)
                queue.append(reader)
    return sorted(seen)


def build(design, spec, source, filename, parent=None, failed=(), cleared=(), checked=()):
    """Parent must have been verified against an independently saved digest."""
    captures = {role: dict(sha256=hashlib.sha256(data).hexdigest(), size=len(data))
                for role, data in (("design", design), ("spec", spec), ("source", source))}
    if parent is not None and parent["captures"]["design"] != captures["design"]:
        raise ValueError("Original design changed. Start a separately reviewed lineage.")
    rules, rows = parse(design), parse(spec)
    if not isinstance(rules, dict) or not rules or not isinstance(rows, list):
        raise ValueError("Expected nonempty design object and spec array")
    if not all(isinstance(v, str) and v.strip() for v in rules.values()):
        raise ValueError("Empty or invalid design rule")
    grouped = defaultdict(list)
    for row in rows:
        if (not isinstance(row, dict) or set(row) != {"id", "symbol", "rule", "requires"}
                or not all(isinstance(row[k], str) and row[k].strip()
                           for k in ("id", "symbol", "rule"))
                or not isinstance(row["requires"], list)
                or not all(isinstance(k, str) for k in row["requires"])
                or len(set(row["requires"])) != len(row["requires"])):
            raise ValueError("Malformed spec enumeration")
        grouped[row["id"]].append(row)

    index = symbols(source)
    nodes, down, up, routes, states = {}, {}, {}, {}, {}
    identities = {}
    issues = []
    old = parent if parent is not None else {}
    outstanding = set(old.get("failed", []))
    failed, cleared = set(failed), set(cleared)
    if failed - rules.keys() or cleared - outstanding or failed & cleared:
        raise ValueError("Unknown failure or invalid clearance")
    outstanding = (outstanding | failed) - cleared

    def pin(kind, slug, payload):
        identity = identifier(Namespace(namespace="sg", kind=kind, slug=slug))
        key = identity["key"]
        if identities.setdefault(key, identity["identity_sha256"]) != identity["identity_sha256"]:
            raise ValueError("Identity prefix collision requires manual crosswalk")
        address = identity["key"] + "@" + revision(payload)
        record = dict(identity, payload=payload)
        if address in nodes and nodes[address] != record:
            raise ValueError("Conflicting address")
        nodes[address] = record
        down.setdefault(address, [])
        up.setdefault(address, [])
        return address

    def link(a, b):
        down[a].append(b)
        up[b].append(a)

    for name in sorted(rules.keys() | grouped.keys()):
        entries = grouped[name]
        route = routes[name] = {}
        problems = []
        if name in rules:
            route["design"] = pin("design", name, dict(rule=rules[name]))
        else:
            problems.append("orphan")
        if name in outstanding:
            problems.append("failed")
        dependencies = sorted({k for row in entries for k in row["requires"]})
        if any(k not in rules for k in dependencies):
            problems.append("unknown-dependency")
        tree = None
        if len(entries) != 1:
            problems.append("duplicate" if entries else "missing")
        else:
            row = entries[0]
            route["spec"] = pin("spec", name, row)
            if name in rules:
                link(route["design"], route["spec"])
                if row["rule"] != rules[name]:
                    problems.append("drift")
            matches = index[row["symbol"]]
            if len(matches) != 1:
                problems.append("ambiguous" if matches else "unresolved")
            else:
                match = matches[0]
                tree = revision(match["tree"])
                payload = dict(file=filename, receipt=captures["source"]["sha256"],
                               symbol=row["symbol"], ast_sha256=tree,
                               path=match["path"], span=match["span"], kind=match["kind"])
                symbol_id = revision([filename, row["symbol"]])
                route["ast"] = pin("ast", "python/" + symbol_id, payload)
                link(route["spec"], route["ast"])
        issues.extend(reason + ":" + name for reason in problems)
        states[name] = dict(rows=revision(entries), requires=dependencies, tree=tree,
                            problems=problems, file=filename)

    for name, state in states.items():
        for dependency in state["requires"]:
            if "spec" in routes[name] and "spec" in routes.get(dependency, {}):
                link(routes[dependency]["spec"], routes[name]["spec"])
    previous = old.get("states", {})
    changed = {k for k in previous.keys() | states.keys() if previous.get(k) != states.get(k)}
    blocked = {k for k, state in states.items() if state["problems"]}
    recheck = affected(previous, states, changed | blocked)
    pending = set(old.get("pending", [])) & states.keys()
    checked = set(checked)
    if checked - pending or checked.intersection(recheck):
        raise ValueError("Only unchanged pending items can be acknowledged")
    return dict(format=FORMAT, epoch=old.get("epoch", -1) + 1,
                parent=revision(parent) if parent is not None else None,
                captures=captures, nodes=nodes, routes=routes, down=down, up=up,
                states=states, issues=sorted(issues), failed=sorted(outstanding),
                cleared=sorted(cleared), changed=sorted(changed),
                recheck=recheck, checked=sorted(checked),
                pending=sorted((pending - checked) | set(recheck).intersection(states)))
