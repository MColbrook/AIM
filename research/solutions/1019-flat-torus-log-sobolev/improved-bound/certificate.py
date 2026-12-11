"""Exact rational arithmetic for the AIM 1019 trial-function bound."""
from collections import defaultdict
from fractions import Fraction as Q

SHELLS = (
    ((1, 0), (0, 1), (1, 1)),
    ((1, -1), (2, 1), (1, 2)),
    ((2, 0), (0, 2), (2, 2)),
)
COEFFICIENTS = (Q(7, 20), Q(1, 40), Q(1, 100))
scale = Q(3, 4)
degree = 24
rho = Q(3, 4)
target = Q(237, 500)
origin = (0, 0)

# For u = 3 f / 4 = 1 + z, form the Fourier coefficients of z.
z = {origin: scale - 1}
for coefficient, shell in zip(COEFFICIENTS, SHELLS):
    for m, n in shell:
        z[m, n] = z[-m, -n] = scale * coefficient / 2

# The first shell sum lies in [-3/2, 3]. Bound each remaining sum by 3.
a, b, d = COEFFICIENTS
assert 1 - rho <= scale * (1 - 3 * a / 2 - 3 * b - 3 * d)
assert scale * (1 + 3 * (a + b + d)) <= 1 + rho

# The powers of z have Fourier coefficients obtained by convolution.
def multiply(p, q):
    out = defaultdict(Q)
    for (i, j), c in p.items():
        for (k, l), d in q.items():
            out[i + k, j + l] += c * d
    return out

def h_coeff(k):
    if k <= 2:
        return (Q(0), Q(2), Q(3))[k]
    return Q(4 * (-1)**(k + 1), k * (k - 1) * (k - 2))

power = {origin: Q(1)}
avg_h = Q(0)
for k in range(1, degree + 1):
    power = multiply(power, z)
    avg_h += h_coeff(k) * power[origin]
tail_h = (
    Q(4, (degree + 1) * degree * (degree - 1))
    * rho**(degree + 1) / (1 - rho)
)

mass = scale**2 * (1 + Q(3, 2) * sum(c*c for c in COEFFICIENTS))
w = mass - 1
assert abs(w) < 1
log_partial = sum((-1)**(k+1) * w**k / k for k in range(1, degree + 1))
log_tail = abs(w)**(degree + 1) / ((degree + 1) * (1 - abs(w)))
lower_entropy = avg_h - tail_h - mass * (log_partial + log_tail)

# At c = 1/2 the three shells have eigenvalues 1, 3, and 4.
energy = scale**2 * Q(3, 2) * (a*a + 3*b*b + 4*d*d)
assert energy == Q(134757, 1280000)
assert lower_entropy > Q(2221, 10000)
assert energy < target * lower_entropy
assert target < Q(1296, 2669)
print("Verified: entropy > 2221/10000 and alpha(T_(1/2)) < 237/500.")
