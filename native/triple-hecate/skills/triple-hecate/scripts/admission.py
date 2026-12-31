"""Finite Hecate profiles. Each cut is a disjoint cylinder in the original product."""
from math import prod
from supergit.hashing import revision


def enumerate_profile(axes, exclude, inactive=None):
    """Walk ordered string domains. The caller supplies approved rules, never guesses.

    A rule matches only when ALL of its named operands have known listed values.
    An inactive axis has no bearing on the outcome in that context. Never fold
    an axis read by any rule. Weight and omitted keys reconstruct every tuple.
    """
    if inactive is None:
        inactive = {}
    names = list(axes)
    if not names or not isinstance(exclude, dict) or not isinstance(inactive, dict):
        raise ValueError('Supply axes and named rules')
    for name, domain in axes.items():
        if (not isinstance(name, str) or not name or not isinstance(domain, list)
                or not domain or not all(isinstance(x, str) and x for x in domain)
                or len(domain) != len(set(domain))):
            raise ValueError('Expected nonempty unique string values for ' + str(name))

    checks = [[] for _ in names]
    for folding, rules in ((False, exclude), (True, inactive)):
        for label, when in rules.items():
            if not label or not isinstance(when, dict) or not when:
                raise ValueError('Each rule needs a name and premises')
            for key, values in when.items():
                if (key not in axes or key in inactive or not isinstance(values, list)
                        or not values or any(v not in axes[key] for v in values)):
                    raise ValueError('Invalid or folded premise in ' + label)
            last = max(names.index(k) for k in when)
            if folding:
                if label not in axes or names.index(label) <= last:
                    raise ValueError('Inactive axes must follow their premises')
            else:
                checks[last].append((label, when))

    profile = dict(axes=list(axes.items()), exclude=list(exclude.items()), inactive=inactive)
    size = [prod(len(axes[k]) for k in names[i:]) for i in range(len(names)+1)]
    cuts, leaves = [], []
    row = {}

    def matches(when):
        return all(row[k] in values for k, values in when.items())

    def walk(i, weight):
        if i == len(names):
            leaves.append(dict(values=row.copy(), count=weight))
            return
        key = names[i]
        if key in inactive and matches(inactive[key]):
            walk(i+1, weight * len(axes[key]))
            return
        for value in axes[key]:
            row[key] = value
            for label, rule in checks[i]:
                if matches(rule):
                    cuts.append(dict(values=row.copy(), rule=label, count=weight * size[i+1]))
                    break
            else:
                walk(i+1, weight)
            del row[key]

    walk(0, 1)
    excluded = sum(c['count'] for c in cuts)
    folded = sum(c['count'] - 1 for c in leaves)
    if excluded + folded + len(leaves) != size[0]:
        raise RuntimeError('Incomplete partition')
    return dict(profile=profile, revision=revision(profile), population=size[0],
                excluded=excluded, folded=folded, cuts=cuts, leaves=leaves)
