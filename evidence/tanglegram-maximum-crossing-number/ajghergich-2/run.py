"""Certify 67 <= gamma(19) <= 68. See README.md for the separate exact replay."""

from bisect import bisect_right
from collections import defaultdict
from functools import cache, lru_cache
from itertools import combinations_with_replacement, product
import json

N = 19
SCALE = 1 << N
CAP = 33
LIMIT = CAP * SCALE
INF = 500 * SCALE


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


@lru_cache(maxsize=40000)
def curve(coeffs):
    """Shifted absolute means scaled to a common denominator."""
    ways = {0: 1}
    for d in coeffs:
        add = defaultdict(int)
        for u, w in ways.items():
            add[u + d] += w
            add[u - d] += w
        ways = add
    at = sum(abs(a) * v for a, v in ways.items())
    slope = ways.get(0, 0)
    out = [at]
    for r in range(1, sum(coeffs) + 1):
        at += slope
        out.append(at)
        slope += 2 * ways.get(r, 0)
    return tuple(v << (N - len(coeffs)) for v in out)


@lru_cache(maxsize=200000)
def mean(coeffs):
    if not coeffs:
        return 0
    if 2 * coeffs[0] >= sum(coeffs):
        return coeffs[0] * SCALE
    return eval_mean(coeffs)


@lru_cache(maxsize=200000)
def eval_mean(ds):
    if not ds:
        return 0
    a = ds[0]
    if a * 2 >= sum(ds):
        return a * SCALE
    b = ds[1]
    rest = ds[2:]
    return (eval_mean((a + b,) + rest) + eval_mean(join((), rest, a - b))) // 2


def cheaper(a, b):
    """Beyond the shorter curve, its expected absolute value equals the shift."""
    x, y = curve(a), curve(b)
    return len(x) <= len(y) and all(p <= q for p, q in zip(x, y))


def retain(values):
    kept = []
    for b in sorted(values, key=lambda seq: (sum(seq), seq)):
        if not any(cheaper(a, b) for a in kept):
            kept.append(b)
    return tuple(kept)


def join(a, b, d):
    return tuple(sorted(a + b + ((d,) if d else ()), reverse=True))


# A split on the right colors its two children red and blue on the left.
# After contracting left cherries, a colored leaf has one of five types.
def totals(types):
    r, rr, b, bb, rb = types
    return r + 2 * rr + rb, b + 2 * bb + rb


@cache
def free_profiles(types):
    """Allow every binary tree on the five types, with repetitions."""
    red, blue = totals(types)
    if red * blue == 0 or sum(types) == 1:
        return ((),)
    out = set()
    for a in product(*(range(n + 1) for n in types)):
        if not any(a):
            continue
        b = tuple(n - k for n, k in zip(types, a))
        if a > b:
            continue
        r, s = totals(a)
        d = abs(r * blue - s * red)
        for u, v in product(free_profiles(a), free_profiles(b)):
            out.add(join(u, v, d))
    return retain(out)


@cache
def free_fees(red, blue, i, j):
    """i and j count left cherries contained in the respective children."""
    a, b = red - 2 * i, blue - 2 * j
    fees = []
    for z in range(min(a, b) + 1):
        types = a - z, i, b - z, j, z
        fees.append(z * SCALE + min(map(mean, free_profiles(types))))
    return tuple(fees)


# Ordinary and restricted tree IDs share a table. Index 2 marks an original cherry.
children = [(), (), (1, 1)]
size = [0, 1, 2]
marks = [0, 0, 1]
first = [(), (0,), (SCALE, SCALE)]
groups = [[], [1], [2]]
minimum = [(), (0,), (SCALE, SCALE)]


@cache
def intern(a, b):
    i = len(children)
    children.append((a, b))
    size.append(size[a] + size[b])
    marks.append(marks[a] + marks[b])
    return i


def pair(a, b):
    if not a or not b:
        return a + b
    return intern(a, b) if a <= b else intern(b, a)


@cache
def free_options(s, t):
    return [
        (i, j, i + j + z, cost)
        for i in range(s // 2 + 1)
        for j in range(t // 2 + 1)
        for z, cost in enumerate(free_fees(s, t, i, j))
    ]


def init():
    """Build all shape IDs, child tables and the free lower bounds."""
    for n in range(3, N + 1):
        group = []
        for k in range(1, n // 2 + 1):
            left, right = groups[k], groups[n - k]
            fees = free_options(k, n - k)
            pairs = product(left, right) if k * 2 < n else combinations_with_replacement(left, 2)
            for a, b in pairs:
                x, y = first[a], first[b]
                tab = [INF] * (n // 2 + 1)
                for i, j, m, d in fees:
                    v = x[i] + y[j] + d
                    if v < tab[m]:
                        tab[m] = v
                key = pair(a, b)
                require(key == len(first), "shape order")
                first.append(tuple(tab))
                group.append(key)
        groups.append(group)
        minimum.append(tuple(map(min, zip(*(first[q] for q in group)))))
    free_profiles.cache_clear()
    print("Unordered rooted shapes", len(groups[N]), flush=True)


@lru_cache(maxsize=22000)
def pieces(t, k):
    """Profiles charged within a partially colored tree. Keep each pair of mark counts."""
    n = size[t]
    if not k:
        return ((0, marks[t], ()),)
    if k == n:
        return ((marks[t], 0, ()),)
    if t == 2:
        return ((0, 0, ()),)
    a, b = children[t]
    p = size[a]
    out = defaultdict(set)
    for r in range(max(0, k + p - n), min(k, p) + 1):
        if a == b and r > k - r:
            break
        d = abs(n * r - p * k)
        for i, j, x in pieces(a, r):
            for h, l, y in pieces(b, k - r):
                out[i + h, j + l].add(join(x, y, d))
    return tuple((i, j, c) for (i, j), v in out.items() for c in (v if len(v) == 1 else retain(v)))


@cache
def allowance(s, t, c):
    return {
        (i, j): LIMIT - v - w - (c - i - j) * SCALE
        for i, v in enumerate(minimum[s])
        for j, w in enumerate(minimum[t])
        if 0 <= c - i - j <= min(s - 2 * i, t - 2 * j)
    }


@lru_cache(maxsize=100000)
def root_prices(t, k):
    """Minimum root fee per pair of retained cherry counts on actual tree t."""
    a, b = children[t]
    p = size[a]
    c = marks[t]
    allowed = allowance(k, N - k, c)
    limit = max(allowed.values(), default=-1)
    out = {}
    for r in range(max(0, k + p - N), min(k, p) + 1):
        d = abs(N * r - k * p)
        lower = d * SCALE
        if lower > limit:
            continue
        for i, j, x in pieces(a, r):
            if mean(x) > limit:
                continue
            for h, l, y in pieces(b, k - r):
                pos = i + h, j + l
                if (
                    lower > allowed.get(pos, -1)
                    or lower >= out.get(pos, INF)
                    or mean(y) > allowed[pos]
                    or mean(x) > allowed[pos]
                ):
                    continue
                value = mean(join(x, y, d))
                if value <= allowed[pos] and value < out.get(pos, INF):
                    out[pos] = value
    return {i * 16 + j: v + (c - i - j) * SCALE for (i, j), v in out.items()}


def other_costs(t):
    a, b = children[t]
    return {i * 16 + j: x + y for i, x in enumerate(first[a]) for j, y in enumerate(first[b])}


def index(rows):
    """For every mark-count pair, form prefix masks ordered by increasing cost."""
    buckets = defaultdict(lambda: defaultdict(int))
    for bit, row in enumerate(rows):
        mask = 1 << bit
        for key, cost in row.items():
            buckets[key][cost] |= mask
    out = {}
    for key, by_cost in buckets.items():
        values = sorted(by_cost)
        prefix = [0]
        for v in values:
            prefix.append(prefix[-1] | by_cost[v])
        out[key] = values, prefix
    return out


def match(prices, table):
    result = 0
    for key, cost in prices.items():
        if key in table:
            values, prefix = table[key]
            result |= prefix[bisect_right(values, LIMIT - cost)]
    return result


def group_candidates():
    """A shape needs a compatible budget for the determinant at the two roots."""
    # Each entry records the greatest possible room left for the root determinant.
    buckets = defaultdict(list)
    for t in groups[N]:
        if min(first[t]) > LIMIT:
            continue
        a, b = children[t]
        k = size[a]
        x, y = first[a], first[b]
        remain = [-1] * 10
        for i, j, c, v in free_options(k, N - k):
            price = x[i] + y[j]
            if price + v <= LIMIT:
                # c-i-j left cherries split here and contribute one apiece.
                d = (LIMIT - price) // SCALE - (c - i - j)
                if d > remain[c]:
                    remain[c] = d
        buckets[k, marks[t]].append((t, tuple(remain)))
    return buckets


def root_sieve():
    """Use integer bitsets to apply both directional root inequalities."""
    buckets = group_candidates()
    out = []
    for p in range(1, 10):
        for k in range(1, p + 1):
            d = (p * k) % N
            d = min(d, N - d)
            for c in range(1, 10):
                if (p, c) not in buckets:
                    continue
                for m in range(1, 10):
                    if (p == k and m > c) or (k, m) not in buckets:
                        continue
                    A = [t for t, b in buckets[p, c] if b[m] >= d]
                    if not A:
                        continue
                    same = p == k and c == m
                    B = A if same else [u for u, b in buckets[k, m] if b[c] >= d]
                    if not B:
                        continue
                    if len(A) > len(B):
                        small, big, h, g = B, A, p, k
                    else:
                        small, big, h, g = A, B, k, p
                    left = [(t, f) for t in small if (f := root_prices(t, h))]
                    if not left:
                        continue
                    right = left if same else [(u, f) for u in big if (f := root_prices(u, g))]
                    if not right:
                        continue
                    # The two tests use the same ordered list of targets.
                    costs = index(other_costs(u) for u, f in right)
                    prices = index(f for u, f in right)
                    for i, (t, f) in enumerate(left):
                        bits = match(f, costs)
                        if same:
                            bits &= (1 << (i + 1)) - 1
                        if not bits:
                            continue
                        bits &= match(other_costs(t), prices)
                        while bits:
                            bit = bits & -bits
                            u = right[bit.bit_length() - 1][0]
                            out.append((t, u) if marks[t] <= marks[u] else (u, t))
                            bits ^= bit
    print("Pairs after both root tests", len(out), flush=True)
    pieces.cache_clear()
    root_prices.cache_clear()
    return out


# A state holds the original cherries that a projection still contains.
@lru_cache(maxsize=5600)
def cuts(t, k):
    n = size[t]
    if k == 0:
        return ((0, t, ()),)
    if k == n:
        return ((t, 0, ()),)
    if t == 2:
        return ((1, 1, ()),)
    a, b = children[t]
    p = size[a]
    out = []
    for r in range(max(0, k + p - n), min(p, k) + 1):
        if a == b and r > k - r:
            break
        d = abs(n * r - p * k)
        l, rhs = cuts(a, r), cuts(b, k - r)
        for (i, j, x), (h, m, y) in (
            combinations_with_replacement(l, 2) if a == b and 2 * r == k else product(l, rhs)
        ):
            out.append((pair(i, h), pair(j, m), join(x, y, d)))
    return tuple(out)


def block(t, k, allowed=None):
    """Group projection pairs by their numbers of original cherries."""
    n = size[t]
    a, b = children[t]
    p = size[a]
    c = marks[t]
    largest = INF if allowed is None else max(allowed.values(), default=-1)
    rows = defaultdict(dict)
    for r in range(max(0, k + p - n), min(p, k) + 1):
        if a == b and r > k - r:
            break
        d = abs(n * r - p * k)
        if d * SCALE > largest:
            continue
        l, rhs = cuts(a, r), cuts(b, k - r)
        for (i, j, x), (h, m, y) in (
            combinations_with_replacement(l, 2) if a == b and 2 * r == k else product(l, rhs)
        ):
            id_ = marks[i] + marks[h], marks[j] + marks[m]
            ub = INF if allowed is None else allowed.get(id_, -1)
            if d * SCALE > ub:
                continue
            amt = mean(join(x, y, d))
            if amt > ub:
                continue
            v = amt + (c - sum(id_)) * SCALE
            key = pair(i, h), pair(j, m)
            row = rows[id_]
            if v < row.get(key, INF):
                row[key] = v
    return tuple(
        (i, j, sorted((v, a, b) for (a, b), v in row.items())) for (i, j), row in rows.items()
    )


@lru_cache(maxsize=6400)
def blocks(t, k):
    return block(t, k)


def assign(u, bs):
    a, b = children[u]
    A, B = first[a], first[b]
    best = INF
    for i, j, row in bs:
        prior = A[i] + B[j]
        for v, x, y in row:
            if v + prior >= best:
                break
            partial = v + cost(x, a)
            if partial + B[j] < best:
                candidate = partial + cost(y, b)
                if candidate < best:
                    best = candidate
    return best


@lru_cache(maxsize=700000)
def cost(t, u):
    """Minimum mean over all matches from the projected tree t into u."""
    if u <= 2:
        return (u - 1) * SCALE
    return assign(u, blocks(t, size[children[u][0]]))


def directed(rows):
    """Keep the pairs that attain the mean cutoff in one direction. Reverse them."""
    bins = defaultdict(list)
    for t, u in rows:
        bins[t, size[children[u][0]]].append(u)
    survivors = []
    for (t, k), targets in sorted(bins.items()):
        # Require a possible payment for some actual target's two children.
        needed = {}
        c = marks[t]
        for u in targets:
            a, b = children[u]
            for i, v in enumerate(first[a]):
                for j, w in enumerate(first[b]):
                    z = c - i - j
                    if 0 <= z <= min(k - 2 * i, N - k - 2 * j):
                        limit = LIMIT - v - w - z * SCALE
                        if limit > needed.get((i, j), -1):
                            needed[i, j] = limit
        choices = block(t, k, needed)
        for u in targets:
            a, b = children[u]
            A, B = first[a], first[b]
            live = False
            for i, j, row in choices:
                prior = A[i] + B[j]
                for v, x, y in row:
                    if v + prior > LIMIT:
                        break
                    partial = v + cost(x, a)
                    if partial + B[j] <= LIMIT and partial + cost(y, b) <= LIMIT:
                        live = True
                        break
                if live:
                    survivors.append((u, t))
                    break
    print("After a projection pass", len(survivors), flush=True)
    return survivors


def visits(t, u, cap):
    """Search the actual leaf labels. A bit in each mask denotes a left leaf."""
    require(size[t] == size[u] and 3 <= size[t] <= N and 0 <= cap <= 37, "visit domain")
    masks = []

    def collect(v, lo):
        if size[v] <= 2:
            return
        x, y = children[v]
        mid = lo + size[x]
        masks.append((((1 << size[x]) - 1) << lo, ((1 << size[y]) - 1) << mid))
        collect(x, lo)
        collect(y, mid)

    collect(t, 0)
    width = 1 << max(0, len(masks) - 1)
    unit = int.from_bytes(b"\x01" * width, "little")
    # Use one representative from each complementary pair of sign assignments.
    vectors = [unit] + [
        int.from_bytes((b"\x00" * (1 << i) + b"\x02" * (1 << i)) * (width >> (i + 1)), "little")
        - unit
        for i in range(len(masks) - 1)
    ]
    high = 128 * unit
    trans = bytes(abs(j - 128) for j in range(256))

    @cache
    def project(v, s):
        if not s:
            return 0
        if s == (1 << size[v]) - 1:
            return v
        a, b = children[v]
        return pair(project(a, s & ((1 << size[a]) - 1)), project(b, s >> size[a]))

    @cache
    def splits(v, s, r):
        if r == 0:
            return (0,)
        if r == s.bit_count():
            return (s,)
        a, b = children[v]
        h = size[a]
        l, rr = s & ((1 << h) - 1), s >> h
        interchangeable = a == b and s == (1 << size[v]) - 1
        ans = []
        for k in range(max(0, r - rr.bit_count()), min(r, l.bit_count()) + 1):
            if interchangeable and k > r - k:
                break
            for i in splits(a, l, k):
                for j in splits(b, rr, r - k):
                    if not (interchangeable and k == r - k and i > j):
                        ans.append(i | (j << h))
        return tuple(ans)

    @lru_cache(maxsize=3000)
    def pack(x, y, z):
        """Each byte contains the score of this column for one sign pattern."""
        a = high
        for sign, (p, q) in zip(vectors, masks):
            d = (p & x).bit_count() * (q & y).bit_count() - (p & y).bit_count() * (
                q & x
            ).bit_count()
            if d:
                a += d * sign
        return z * unit + int.from_bytes(a.to_bytes(width, "little").translate(trans), "little")

    @cache
    def moves(s, v):
        """A split spends its excess over the minimum mean for this task."""
        a, b = children[v]
        A, B = first[a], first[b]
        T = project(t, s)
        here = cost(T, v)
        out = []
        for x in splits(t, s, size[a]):
            y = s ^ x
            i, j = project(t, x), project(t, y)
            z = marks[T] - marks[i] - marks[j]
            row = [
                abs(
                    (p & x).bit_count() * (q & y).bit_count()
                    - (p & y).bit_count() * (q & x).bit_count()
                )
                for p, q in masks
            ]
            w = mean(tuple(sorted(filter(None, row), reverse=True))) + z * SCALE - here
            if w + A[marks[i]] + B[marks[j]] > room:
                continue
            delta = w + cost(i, a) + cost(j, b)
            require(delta >= 0, "mean is minimal")
            if delta <= room:
                out.append((delta, x, y, z))
        return tuple(sorted(out))

    def dfs(pending, parity, slack, score):
        """Reject if any packed layout plus the future parity cost exceeds cap."""
        if not pending:
            return True
        _, v, s = pending[-1]
        a, b = children[v]
        after = parity - size[v] // 2 + size[a] // 2 + size[b] // 2
        add = (127 - cap + after) * unit
        for delta, x, y, z in moves(s, v):
            if delta > slack:
                break
            new = score + pack(x, y, z)
            if (new + add) & high:
                continue
            todo = list(pending[:-1])
            if size[a] > 2:
                todo.append((impact(a), a, x))
            if size[b] > 2:
                todo.append((impact(b), b, y))
            if dfs(tuple(sorted(todo)), after, slack - delta, new):
                return True
        return False

    def impact(v):
        a, b = children[v]
        return size[a] * size[b]

    room = cap * SCALE - cost(t, u)
    eligible = room >= 0 and dfs(((impact(u), u, (1 << size[t]) - 1),), size[t] // 2, room, 0)
    for f in (project, splits, pack, moves):
        f.cache_clear()
    return eligible


# Match equal labels. These are the two 19-leaf trees in t-choudhury's PR 130.
LEFT = (
    ((6, (12, 11)), ((16, 9), 10)),
    (((14, (17, 3)), (0, (1, 2))), ((15, (13, (4, 18))), ((5, 7), 8))),
)
RIGHT = (
    ((((6, 13), 2), (3, (10, 8))), ((7, ((11, 18), 14)), ((0, 9), 15))),
    ((4, (16, 17)), ((5, 12), 1)),
)


def comparisons(tree):
    """Return all pairs grouped by the fork that can change their relative order."""
    masks = []
    inverse = 0

    def descend(t):
        nonlocal inverse
        if isinstance(t, int):
            return (t,)
        a, b = map(descend, t)
        mask = 0
        for i in a:
            for j in b:
                bit = 1 << (min(i, j) * N + max(i, j))
                mask |= bit
                if i > j:
                    inverse |= bit
        masks.append(mask)
        return a + b

    require(sorted(descend(tree)) == list(range(N)), "witness labels")
    require(
        len(masks) == N - 1 and sum(x.bit_count() for x in masks) == N * (N - 1) // 2, "pair counts"
    )
    return masks, inverse


def count_example(left, right):
    rows, x = comparisons(left)
    cols, y = comparisons(right)
    crossed = x ^ y
    sizes = [(c, c.bit_count()) for c in cols]
    best = N * N
    for i in range(1 << (N - 2)):
        if i:
            crossed ^= rows[(i & -i).bit_length() - 1]
        total = 0
        for mask, n in sizes:
            d = (mask & crossed).bit_count()
            total += min(d, n - d)
        best = min(best, total)
    return best


def example_shape(t):
    if isinstance(t, int):
        return 1
    a, b = map(example_shape, t)
    return 2 if a == b == 1 else pair(a, b)


def main():
    lower = count_example(LEFT, RIGHT)
    require(lower == count_example(RIGHT, LEFT) == 67, "example count")
    print("Left", str(LEFT).replace(" ", "") + ";")
    print("Right", str(RIGHT).replace(" ", "") + ";")
    print("Match equal labels. Minimum crossings", lower, flush=True)
    init()
    require(len(groups[N]) == 127912, "shape count")
    pairs = root_sieve()
    require(len(pairs) == 315574, "root screen")
    live = directed(directed(pairs))
    require(len(live) == 147, "projected screen")
    for t, u in live:
        if cost(t, u) < cost(u, t):
            t, u = u, t
        require(not visits(t, u, CAP), "a matching survives")
    print("Excluded all 147 remaining shape pairs at agreement", CAP, flush=True)
    # At the shapes of the given example only, test the stronger cutoff as well.
    a, b = example_shape(LEFT), example_shape(RIGHT)
    require(not visits(a, b, 35), "a better match on the example shapes")
    small = pair(2, 2)
    require(visits(small, small, 4) and not visits(small, small, 3), "four-leaf controls")
    print("The given shape pair has maximum 67 over all leaf matchings.")
    upper = (N * (N - 1) // 2 - CAP - 2) // 2
    print(json.dumps({"interval": [str(lower), str(upper)]}))


if __name__ == "__main__":
    main()
