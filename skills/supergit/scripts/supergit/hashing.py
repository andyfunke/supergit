"""Supergit hashkeys: a key that says where its node sits, a revision, and a receipt.

A reference is key@revision. The key is NAMESPACE:20 hex digits, read as five groups of four from
the top of the tree down. In each group the first digit is the kind of node (LEGEND) and the other
three are its number among its siblings of that kind, from 001. Groups not used are 0000, so a key
of zeros alone is the top. A node's parent is its key without the last used group, its children
are the keys with one group more, and sorting keys gives the tree in order.

    postmark:e003 5009 7004 a001 0000    attempt 1 of test 4 of step 9 of epoch 3

A number is given once and never again, so a new sibling takes the next one and no key changes.
A node put under another parent is another node: it gets a key there, and its unchanged revision
shows that it holds the same content. The names behind the numbers are kept in one table.

usage: hashing.py position KEY | legend | revision FILE | receipt FILE
"""
import hashlib
import json
import re
import sys
from pathlib import Path

# digit: (kind, the kinds that may stand under it)
LEGEND = {
    '0': ('top', '1234ef'),
    '1': ('section', '2'),       # a section of a source document
    '2': ('piece', '2'),         # a rule, row, paragraph or entry
    '3': ('handoff', '5f'),      # one epoch's result handed to another
    '4': ('gate', '5f'),         # a settle, join or delivery that belongs to no epoch
    '5': ('step', '7a'),         # one position of the rail
    '6': ('value', ''),          # what an attempt returned
    '7': ('test', 'a'),
    '8': ('edit', ''),
    '9': ('case', '6a'),         # a defect that is watched
    'a': ('attempt', '68'),
    'c': ('canary', ''),
    'd': ('function', 'c'),
    'e': ('epoch', '59f'),       # one feature, or the whole app
    'f': ('file', 'd'),
}
KEY = re.compile(r'([a-z][a-z0-9_-]*):([0-9a-f]{20})')


def top(namespace):
    return position(namespace + ':' + '0' * 20)['key']


def position(reference):
    """Where a node sits, read from its key alone. A string that is no position is refused."""
    key, _, revision = reference.partition('@')
    match = KEY.fullmatch(key)
    if not match:
        raise ValueError('not a hashkey: ' + reference)
    groups = re.findall('....', match[2])
    used = [g for g in groups if g != '0000']
    under = '0'
    for group in used:
        if group[0] not in LEGEND[under][1] or group[1:] == '000':
            raise ValueError('not a position: ' + key)
        under = group[0]
    if groups != used + ['0000'] * (5 - len(used)):
        raise ValueError('not a position: ' + key)
    name = lambda path: match[1] + ':' + ''.join(path).ljust(20, '0')
    path = [(LEGEND[g[0]][0], int(g[1:], 16)) for g in used]
    return dict(key=key, revision=revision or None, namespace=match[1], kind=LEGEND[under][0],
                number=path[-1][1] if path else None, depth=len(used), path=path,
                parent=name(used[:-1]) if used else None, stem=match[1] + ':' + ''.join(used),
                children=[LEGEND[k][0] for k in LEGEND[under][1]] if len(used) < 5 else [])


def child(parent, kind, number):
    """The key of one child. `kind` is the legend's word or its digit."""
    digit = kind if kind in LEGEND else next((d for d, (n, _) in LEGEND.items() if n == kind), '')
    if not 1 <= number <= 0xfff:
        raise ValueError(f'{parent} has no room for {kind} {number}')
    return position(f"{position(parent)['stem']}{digit}{number:03x}".ljust(
        parent.index(':') + 21, '0'))['key']


class Names(dict):
    """The table behind the numbers: (parent, kind, name) -> key. Entries are only ever added."""

    def __init__(self, rows=()):
        super().__init__()
        self.last = {}
        for key, name in rows:
            self.learn(key, name)

    def learn(self, key, name):
        at = position(key)
        place = at['parent'], at['kind']
        self[(*place, name)] = key
        self.last[place] = max(at['number'], self.last.get(place, 0))
        return key

    def place(self, parent, kind, name):
        """The key of this child, given the next number if it is new."""
        if (parent, kind, name) in self:
            return self[parent, kind, name]
        return self.learn(child(parent, kind, self.last.get((parent, kind), 0) + 1), name)

    def rows(self):
        return [[key, name] for (_, _, name), key in self.items()]


def reject_number(value):
    raise ValueError(f"Use integer units or a quoted decimal instead of {value}")


def unique_fields(pairs):
    result = {}
    for field, value in pairs:
        if field in result:
            raise ValueError(f"Duplicate field: {field}")
        result[field] = value
    return result


def parse(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_fields,
                      parse_float=reject_number, parse_constant=reject_number)


def revision(value):
    canonical = json.dumps(value, ensure_ascii=False, sort_keys=True,
                           separators=(",", ":"), allow_nan=False).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def main(serialization="trismegistus-json-v1"):
    command, *args = sys.argv[1:] or ['']
    try:
        if command == 'position' and len(args) == 1:
            found = position(args[0])
        elif command == 'legend' and not args:
            found = {d: dict(kind=k, children=[LEGEND[c][0] for c in under])
                     for d, (k, under) in LEGEND.items()}
        elif command in ('revision', 'receipt') and len(args) == 1:
            data = sys.stdin.buffer.read() if args[0] == '-' else Path(args[0]).read_bytes()
            found = dict(serialization=serialization, revision_sha256=revision(parse(data))) \
                if command == 'revision' else \
                dict(byte_length=len(data), capture_representation="exact-bytes",
                     receipt_sha256=hashlib.sha256(data).hexdigest())
        else:
            raise SystemExit(__doc__)
    except (ValueError, OSError) as error:
        raise SystemExit(f'{command}: {error}')
    print(json.dumps(found, sort_keys=True))


if __name__ == "__main__":
    main()
