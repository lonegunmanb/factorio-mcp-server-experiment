"""Check documented circuit/math specifications; never connects to a Factorio save."""

from itertools import product
from math import isclose


def trunc_div(a, b):
    if not b:
        raise ValueError("division by zero is outside these reference examples")
    return (1 if a * b >= 0 else -1) * (abs(a) // abs(b))


def latch(set_value, reset_value, previous, reset_priority=True):
    if reset_priority:
        return int((set_value > 0 or previous > 0) and reset_value == 0)
    return int(set_value > 0 or (previous > 0 and reset_value == 0))


def test_latches():
    for q, s, r in product((0, 1), repeat=3):
        expected_rs = 0 if r else 1 if s else q
        expected_sr = 1 if s else 0 if r else q
        assert latch(s, r, q) == expected_rs
        assert latch(s, r, q, False) == expected_sr
    charge = [100, 19, 20, 50, 89, 90, 89, 20, 19]
    q = 0
    actual = []
    for a in charge:
        q = int(a < 20 or (q > 0 and a < 90))
        actual.append(q)
    assert actual == [0, 1, 1, 1, 1, 0, 0, 0, 1]


def test_clocks_and_edges():
    for threshold in (2, 30, 60):
        feedback = 0
        input_values = []
        for _ in range(threshold * 3):
            network = feedback + 1
            input_values.append(network)
            feedback = network if network < threshold else 0
        assert input_values == list(range(1, threshold + 1)) * 3
    feedback = 0
    values = []
    for _ in range(181):
        values.append(feedback)
        feedback = feedback + 1 if feedback < 59 else 0
    pulses = [i for i, value in enumerate(values) if value == 0]
    assert pulses == [0, 60, 120, 180]
    signal = [0, 1, 1, 1, 0, 0, 1, 0]
    differences = [x - (signal[i - 1] if i else 0) for i, x in enumerate(signal)]
    assert differences == [0, 1, 0, 0, -1, 0, 1, -1]
    assert sum(delta > 0 for delta in differences) == 2


def test_delayed_sample_hold():
    # D and C have one tick latency; write and hold gates add one more tick.
    frames = [(7, 1, 0), (0, 0, 0), (-3, 1, 0), (0, 0, 0),
              (0, 0, 0), (0, 1, 0), (0, 0, 0), (9, 1, 1),
              (0, 0, 0), (0, 0, 0)]
    data = w = r = memory = 0
    output = []
    expected_current = 0
    expected = []
    for value, write, reset in frames:
        if reset:
            expected_current = 0
        elif write:
            expected_current = value
        expected.append(expected_current)
        memory = 0 if r else data if w else memory
        output.append(memory)
        data, w, r = value, write, reset
    assert output[1:] == expected[:-1]
    assert output[1] == 7 and output[3] == -3 and output[6] == 0


def test_math_and_capacities():
    assert trunc_div(-21, 10) == -2
    assert -13 - trunc_div(-13, 3) * 3 == -1
    for a, b in product(range(-12, 13), repeat=2):
        numerator = (a + b) ** 2 - (a - b) ** 2
        assert numerator % 4 == 0 and trunc_div(numerator, 4) == a * b
    assert (46340 ** 2) <= 2147483647 < (46341 ** 2)
    assert isclose(1.8 / 0.9, 2)
    assert isclose(1200 / 6, 200)
    assert isclose(1.8 / 4, 0.45)
    assert isclose(70 * 0.060 / 5, 0.84)
    assert isclose(0.95 * 1.04, 0.988)
    assert isclose(max(0.2, 1 - 0.3 * 3), 0.2)


def main():
    checks = [test_latches, test_clocks_and_edges, test_delayed_sample_hold,
              test_math_and_capacities]
    for check in checks:
        check()
        print(f"PASS {check.__name__}")
    print("All reference specifications passed. This is not an in-game wiring test.")


if __name__ == "__main__":
    main()
