"""Checks for decide.py. Run: python code/test_decide.py"""
import math

import numpy as np

from decide import beta_star, decide, gain, icc, main, pooled


def fails(f, *a, **k):
    try:
        f(*a, **k)
    except ValueError:
        return True
    return False


rng = np.random.default_rng(0)
s = rng.standard_normal(2000)
v = np.exp(s)

# hand-computed: top 1 of 4 has outcome 6, overall mean 3
assert gain(np.array([1, 2, 3, 4.0]), np.array([1, 2, 3, 6.0]), 1) == 2
# four-way tie for one place: expected outcome is the mean, so no gain
assert gain(np.ones(4), np.array([1, 2, 3, 6.0]), 1) == 1
# no selection gain means concentration needs returns to scale above 1
assert beta_star(1, 0.1) == 1 and math.isclose(beta_star(10, 0.1), 0)

assert decide(s, v, 0.1, (0.9, 1.0))["verdict"] == "concentrate"
assert decide(s, v, 0.1, (0.0, 0.1))["verdict"] == "spread"
assert decide(s, v, 0.1, (0.2, 0.9))["verdict"] == "undecided"
# rescaling scores or outcomes changes nothing
assert math.isclose(decide(s, v, 0.1, (0, 1))["gain"], decide(5 * s + 2, 7 * v, 0.1, (0, 1))["gain"])

assert fails(decide, s[:50], v[:50], 0.1, (0.5, 0.9))        # 5 selected: too few
assert fails(decide, s, -v, 0.1, (0.5, 0.9))                 # negative outcomes
assert fails(decide, np.r_[s[:-1], np.nan], v, 0.1, (0.5, 0.9))
assert fails(decide, s, v, 0.1, (0.9, 0.5))

# reliability: true value 1/(1+1) = 0.5
g = [x + rng.standard_normal(3) for x in rng.standard_normal(20000)]
assert abs(icc(g) - 0.5) < 0.02
assert math.isclose(pooled(0.5, 3), 0.75)

try:
    main(["outcome", "no-such-file.csv", "--select", "0.1", "--beta", "0.5", "0.9"])
    raise AssertionError("missing file accepted")
except SystemExit as e:
    assert "error" in str(e)
print("all checks passed")
