"""Finite checks for the ninefold construction in proof.md.

Run with Python 3: python3 research/solutions/612-hamilton-square-decomposition/verify.py
All input tables are below. A cycle is its oriented vertex order, and the
vertex in column c and row y has label 9*c + y. Indices start at zero.
"""

ROWS = tuple(range(9))
DISTANCES = (0, 1, 2, 4, 8)

# Fixed input cycles, with the reserved pair first. At 13 the pairs overlap.
STEPS = {
    13: (1, 4, 16),
    17: (1, 4, 3, 12),
    29: (1, 4, 16, 6, 24, 9, 7),
    37: (1, 4, 16, 27, 34, 25, 26, 30, 9),
}

# Section 3: increments, rows, used shifts and remaining shifts.
TEMPLATES = {
    "U": ((8, 0, 0, 1, 1, -2, -2, 4, -8), "018254376",
          ("1234", "2368", "1235", "678", "168"),
          ("", "01457", "04678", "012345", "023457")),
    "D": ((8, 0, 0, 1, 1, -2, 2, -4, -4), "018527364",
          ("1234", "3568", "2348", "246", "168"),
          ("", "01247", "01567", "013578", "023457")),
}

# Section 4: column step, cyclic list a, cyclic adjacent sums.
LISTS = {
    "U": ((1, "04517", "40687"), (4, "03254", "35704"), (4, "1", "2")),
    "D": ((1, "01427", "15607"), (4, "057", "537"), (4, "138", "420")),
}
WALKS = {
    (5, "04517"): ("01234040404", (38, 29, 44, 35, 41)),
    (5, "03254"): ("01234040404", (26, 23, 29, 35, 41)),
    (1, "04517"): ("0123232343404", (44, 44, 44, 40, 49)),
    (1, "03254"): ("0432123212104", (35, 40, 41, 32, 34)),
    (3, "01427"): ("012123234343404", (50, 44, 37, 38, 41)),
    (3, "057"): ("010121212010101", (56, 74, 50)),
    (3, "138"): ("010121212010101", (50, 74, 56)),
}


def digits(text):
    return tuple(map(int, text))


def check(ok, *where):
    if not ok:
        raise AssertionError(where)


def adjacent(a):
    return tuple((x + y) % 9 for x, y in zip(a, a[1:] + a[:1]))


def check_tables():
    for name, (v, rows, used, remaining) in TEMPLATES.items():
        z = digits(rows)
        check(len(v) == 9 and sum(v) == 2 and sorted(z) == list(ROWS), name, v, z)
        types = {d: [] for d in DISTANCES}
        for i in ROWS:
            for k in (1, 2):
                d = sum(v[(i + j) % 9] for j in range(k))
                s = (z[(i + k) % 9] - z[i]) % 9
                if d < 0:
                    d, s = -d, -s % 9
                if d == 0:
                    s = min(s, 9 - s)
                types[d].append(s)

        filled = {d: [] for d in DISTANCES}
        for d, word, sums in LISTS[name]:
            a = digits(word)
            check(adjacent(a) == digits(sums), name, word, adjacent(a))
            filled[d].extend(a)
            filled[2*d].extend(adjacent(a))
        for i, d in enumerate(DISTANCES):
            # Compare sorted lists with multiplicities, including the empty cell.
            check(sorted(types[d]) == sorted(digits(used[i])), name, d, types[d])
            check(sorted(filled[d]) == sorted(digits(remaining[i])), name, d, filled[d])
            all_shifts = range(1, 5) if d == 0 else ROWS
            check(sorted(types[d] + filled[d]) == list(all_shifts), name, d, "partition")


def check_shifts(shifts, first=ROWS, second=ROWS):
    """Check both distances at every position, including the last-to-first sum."""
    b = len(shifts[0])
    for t, s in enumerate(shifts):
        check(len(s) == b and sum(s) % 3 != 0, b, "total", t, sum(s))
    for j in range(b):
        one = sorted(s[j] for s in shifts)
        two = sorted((s[j] + s[(j+1) % b]) % 9 for s in shifts)
        check(one == sorted(first) and two == sorted(second), b, j, one, two)


def walk_shifts(b, word):
    a = digits(word)
    m = len(a)
    if m == 1:
        check(b % 3 != 0 and a == (1,), b, word)
        return (a * b,)
    r = b % 6
    text, totals = WALKS[r, word]
    h0 = digits(text)
    check(len(h0) == {5: 11, 1: 13, 3: 15}[r] and b >= len(h0), b, word)
    copies = (b - len(h0)) // 6
    h = h0 + digits("010101") * copies
    for walk in (h0, h):
        check(walk[0] == 0 and max(walk) < m, word, walk)
        for x, y in zip(walk, walk[1:] + walk[:1]):
            check((y - x) % m in (1, m-1), word, x, y)
    shifts = tuple(tuple(a[(t+x) % m] for x in h) for t in range(m))
    initial = tuple(sum(s[:len(h0)]) for s in shifts)
    check(initial == totals and all(x % 3 for x in initial), r, word, initial)
    for t, s in enumerate(shifts):
        extra = 3 * copies * (a[t] + a[(t+1) % m])
        check(len(s) == b and sum(s) == totals[t] + extra, b, word, t, sum(s))
    return shifts


def every_fourth(cycle):
    return tuple(cycle[4*i % len(cycle)] for i in range(len(cycle)))


def four_shifts(s):
    b = len(s)
    return tuple(sum(s[(4*i+j) % b] for j in range(4)) % 9 for i in range(b))


def ordinary(b):
    """Section 2. Store M_i(t) and N_i(t) by lift t first, then position i."""
    A, B = digits("012463857"), digits("124603578")
    delta = tuple((A[t] + B[t] - t) % 3 for t in ROWS)
    check(delta == digits("121121121"), "A+B-I", delta)
    r = b % 3
    perms = [ROWS] * b
    if r == 0:
        perms[0] = digits("123456780")
    else:
        for i in range(r):
            perms[4*i], perms[4*i+2] = A, B
    M = tuple(zip(*perms))
    u = M[0]
    offsets = four_shifts(u)
    N = tuple(tuple((4*(s[i] - u[i]) + offsets[i]) % 9 for i in range(b)) for s in M)
    check_shifts(M)
    check_shifts(N)
    for t in ROWS:
        if r:
            check(sum(M[t]) % 3 == r * delta[t] % 3, b, "M", t)
        else:
            check(sum(M[t]) % 9 == (b*t + 1) % 9, b, "M", t)
        check((sum(N[t]) - 4*sum(M[t])) % 9 == 0, b, "N", t)
    for t in (0, 1):
        check(M[t] == tuple((x+t) % 9 for x in u), b, "M difference", t)
        check(N[t] == four_shifts(M[t]), b, "four shifts", t)
    return M, N


def special_13(x, y):
    u, w = four_shifts(x), four_shifts(y)
    check(u == digits("3737756778271") and w == digits("0478401443345"), "u,w", u, w)
    P, Q, R = digits("012537486"), digits("028346175"), digits("051273468")
    T = (ROWS, ROWS, P, Q, ROWS, P, P, ROWS, ROWS, P, Q, ROWS, R)
    for left, right, sums in ((ROWS, P, "024873165"), (ROWS, Q, "031682754"),
                              (ROWS, R, "063528147"), (P, Q, "031874562")):
        actual = tuple((a+b) % 9 for a, b in zip(left, right))
        check(actual == digits(sums) and sorted(actual) == list(ROWS), sums, actual)
    shifts = tuple(tuple((u[i] + T[i][t]) % 9 for i in range(13)) for t in ROWS)
    check_shifts(shifts)
    check(shifts[0] == u and shifts[6] == w, "special lifts 0 and 6")
    totals = tuple(map(sum, shifts))
    check(totals == (70, 71, 35, 35, 49, 53, 47, 56, 52), "special totals", totals)
    return shifts


def tour(columns, s):
    cycle = []
    y = 0
    for _ in ROWS:
        for c, shift in zip(columns, s):
            cycle.append(9*c + y)
            y = (y + shift) % 9
    check(y == 0, "tour closure")
    return tuple(cycle)


def reserved(columns):
    b = len(columns)
    name = "D" if b % 3 == 0 else "U"
    v, rows, _, _ = TEMPLATES[name]
    z = digits(rows)
    cycles = []
    for t in ROWS:
        cycle = []
        j = 0
        for _ in range(b):
            for step, row in zip(v, z):
                cycle.append(9*columns[j] + (row+t) % 9)
                j = (j + step) % b
        check(j == 0, b, "block closure")
        cycles.append(tuple(cycle))

    starts = {}
    for d, word, sums in LISTS[name]:
        order = columns if d == 1 else every_fourth(columns)
        shifts = walk_shifts(b, word)
        check_shifts(shifts, digits(word), digits(sums))
        starts[word] = (len(cycles), shifts)
        cycles.extend(tour(order, s) for s in shifts)
    check(len(cycles) == 20, b, "reserved")
    return cycles, starts


def lift(base, pairs):
    b = len(base[0])
    check(b >= 13 and b % 4 == 1, b)
    i, j = pairs[0]
    cycles, starts = reserved(base[i])
    if b == 13:
        start, shifts = starts["03254"]
        special = special_13(shifts[1], shifts[2])
        end = len(cycles)
        cycles.extend(tour(base[2], s) for s in special)
        return cycles, ((start+1, end), (start+2, end+6))

    a, c = pairs[1]
    M, N = ordinary(b)
    offsets = {}
    for k, columns in enumerate(base):
        if k not in (i, j):
            offsets[k] = len(cycles)
            cycles.extend(tour(columns, s) for s in (N if k == c else M))
    return cycles, tuple((offsets[a]+t, offsets[c]+t) for t in (0, 1))


def verify(n, cycles, pairs):
    check(4*len(cycles) == n-1 and len(pairs) == 2, n, "counts")
    check(len({i for pair in pairs for i in pair}) == (3 if n == 13 else 4), n, pairs)
    for i, j in pairs:
        check(every_fourth(cycles[i]) == cycles[j], n, "fourth step", i, j)

    # For 0 <= lo < hi < n, the slots for a fixed hi form one contiguous row.
    seen = bytearray(n*(n-1)//2)
    vertices = list(range(n))
    for k, cycle in enumerate(cycles):
        check(sorted(cycle) == vertices, n, k, "Hamilton cycle")
        for i, x in enumerate(cycle):
            for y in (cycle[i-1], cycle[i-2]):
                lo, hi = (x, y) if x < y else (y, x)
                slot = hi*(hi-1)//2 + lo
                if seen[slot]:
                    raise AssertionError((n, k, "repeated edge", lo, hi))
                seen[slot] = 1
    count = seen.count(1)
    check(count == len(seen), n, "missing edges", len(seen) - count)
    print(f"n={n:4}  squares={len(cycles):3}  edges={count:6}  pairs={pairs}  OK")


def main():
    check_tables()
    for p, steps in STEPS.items():
        base = [tuple(i*d % p for i in range(p)) for d in steps]
        pairs = ((0, 1), (1, 2)) if p == 13 else ((0, 1), (2, 3))
        verify(p, base, pairs)
        cycles, kept = lift(base, pairs)
        verify(9*p, cycles, kept)
        if p == 13:
            at_117 = cycles, kept
    cycles, kept = lift(*at_117)
    verify(1053, cycles, kept)
    print("U, D, adjacent sums, seven closed walks, ordinary and special lifts: OK")


if __name__ == "__main__":
    main()
