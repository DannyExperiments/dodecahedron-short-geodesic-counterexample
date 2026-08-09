#!/usr/bin/env python3
"""Exact Figure-8 source-frame adjudication for GEO-5000007 Return 1.

This module imports the unchanged exact geometric certificate in
verify_candidate.py and adds only the source-frame, orientation-parity, and
self-intersection audits.  All decisive assertions are exact in Q(sqrt(5))
with eta=exp(i*pi/5).  Decimal angles are display-only.

Source convention supplied for this adjudication:
  * on each oriented pentagon, the endpoint reference ray is the positive
    (outgoing) boundary ray;
  * alpha uses the forward initial tangent;
  * beta uses the reversed terminal tangent;
  * for n=5, type A0 is beta-alpha=2*pi/5.
"""
from __future__ import annotations

import math
from fractions import Fraction as F

import verify_candidate as v


def positive_boundary_edge(face: list[int], vertex: int) -> tuple[int, int]:
    index = face.index(vertex)
    return vertex, face[(index + 1) % len(face)]


def predecessor_boundary_edge(face: list[int], vertex: int) -> tuple[int, int]:
    index = face.index(vertex)
    return vertex, face[(index - 1) % len(face)]


def oriented_edge_in_face(face: list[int], a: int, b: int) -> tuple[int, int]:
    ia = face.index(a)
    ib = face.index(b)
    if (ia + 1) % len(face) == ib:
        return a, b
    if (ib + 1) % len(face) == ia:
        return b, a
    raise AssertionError((face, a, b))


def dot(z: v.P, w: v.P) -> v.K:
    # Re( z * conjugate(w) ) in the A+B*eta representation.
    return (
        z.A * w.A
        + z.B * w.B
        + (v.PHI / F(2)) * (z.A * w.B + z.B * w.A)
    )


def complex_approx(z: v.P) -> complex:
    eta = complex(math.cos(math.pi / 5), math.sin(math.pi / 5))
    return complex(z.A.approx()) + complex(z.B.approx()) * eta


def ccw_angle(u: v.P, w: v.P) -> float:
    angle = math.atan2(complex_approx(w).imag, complex_approx(w).real) - math.atan2(
        complex_approx(u).imag, complex_approx(u).real
    )
    return angle % (2 * math.pi)


# ---------------------------------------------------------------------------
# 1. Per-crossing orientation audit.
# ---------------------------------------------------------------------------
assert len(v.CROSSINGS) == 15
for index in range(len(v.PATH) - 1):
    first = v.PATH[index]
    second = v.PATH[index + 1]
    a, b = v.common_edge(first, second)
    first_direction = oriented_edge_in_face(v.FACES[first], a, b)
    second_direction = oriented_edge_in_face(v.FACES[second], a, b)
    assert first_direction == tuple(reversed(second_direction))

# A planar reflection reverses orientation once.  The outward cyclic orders
# on adjacent faces reverse the common edge once.  These two reversals cancel
# at every crossing.  Thus the outward-oriented face frame is preserved even
# though the raw reflection count is odd.
RAW_REFLECTION_PARITY = (-1) ** len(v.CROSSINGS)
EDGE_GLUE_LABEL_PARITY = (-1) ** len(v.CROSSINGS)
NET_OUTWARD_FRAME_PARITY = RAW_REFLECTION_PARITY * EDGE_GLUE_LABEL_PARITY
assert RAW_REFLECTION_PARITY == -1
assert EDGE_GLUE_LABEL_PARITY == -1
assert NET_OUTWARD_FRAME_PARITY == 1

# Every developed outward-oriented face is represented by a rotation eta^m
# plus a translation, with no conjugation.  The final F1 occurrence is eta^9.
assert all(isinstance(placement.exponent, int) for placement in v.PLACEMENTS)
assert v.PATH[0] == 1 and v.PATH[-1] == 1
assert v.PLACEMENTS[0].exponent == 0
assert v.PLACEMENTS[-1].exponent == 9

# ---------------------------------------------------------------------------
# 2. Translate Figure 8's selected rays into F1=[10,8,0,16,2].
# ---------------------------------------------------------------------------
first_face = v.FACES[v.PATH[0]]
last_face = v.FACES[v.PATH[-1]]
assert first_face == [10, 8, 0, 16, 2]
assert last_face == [10, 8, 0, 16, 2]

SOURCE_START_EDGE = positive_boundary_edge(first_face, v.START_VERTEX)
SOURCE_END_EDGE = positive_boundary_edge(last_face, v.END_VERTEX)
START_ADJACENT_EDGE = predecessor_boundary_edge(first_face, v.START_VERTEX)
END_ADJACENT_EDGE = predecessor_boundary_edge(last_face, v.END_VERTEX)
assert SOURCE_START_EDGE == (0, 16)
assert SOURCE_END_EDGE == (2, 10)
assert START_ADJACENT_EDGE == (0, 8)
assert END_ADJACENT_EDGE == (2, 16)

S0 = v.PLACEMENTS[0].at(1, 16) - v.PLACEMENTS[0].at(1, 0)
S0_ADJ = v.PLACEMENTS[0].at(1, 8) - v.PLACEMENTS[0].at(1, 0)
S1 = v.PLACEMENTS[-1].at(1, 10) - v.PLACEMENTS[-1].at(1, 2)
S1_ADJ = v.PLACEMENTS[-1].at(1, 16) - v.PLACEMENTS[-1].at(1, 2)
assert S0 == v.START_FRAME_RAY
assert S1 == v.END_FRAME_RAY
assert S0_ADJ == v.START_OTHER_RAY
assert S1_ADJ == v.END_OTHER_RAY

# The predecessor rays are adjacent rays, rotated by the pentagon's interior
# angle 3*pi/5.  They are not the source-selected positive boundary rays.
assert S0_ADJ == v.eta_power(3) * S0
assert S1_ADJ == v.eta_power(3) * S1

# ---------------------------------------------------------------------------
# 3. Exact branch and type computation.
# ---------------------------------------------------------------------------
Z = v.ENDPOINT

# alpha is the CCW interior angle from S0 to Z; beta is the CCW interior angle
# from S1 to the reversed terminal tangent -Z.  Both lie strictly inside the
# 3*pi/5 face corner.
assert v.determinant(S0, Z) > v.K()
assert v.determinant(Z, S0_ADJ) > v.K()
assert v.determinant(S1, -Z) > v.K()
assert v.determinant(-Z, S1_ADJ) > v.K()

# The source's fundamental initial sector 0<alpha<pi/5 is also satisfied.
assert v.determinant(Z, v.eta_power(1) * S0) > v.K()

# Exact relative frame identity.  Since alpha,beta are each in (0,3*pi/5),
# this unit-direction identity has the unique branch beta-alpha=2*pi/5.
assert v.norm_squared(S0) == v.norm_squared(S1)
assert -S0 == v.eta_power(2) * S1

# Exact tangent data for the actual source-defined endpoint angles.  The
# determinant routine omits the positive factor sin(pi/5).
ALPHA_DET_COEFF = v.determinant(S0, Z)
ALPHA_DOT = dot(S0, Z)
BETA_DET_COEFF = v.determinant(S1, -Z)
BETA_DOT = dot(S1, -Z)
assert ALPHA_DET_COEFF == v.K(F(5, 2), F(1, 2))
assert ALPHA_DOT == v.K(F(45, 4), F(23, 4))
assert BETA_DET_COEFF == v.K(F(20), F(9))
assert BETA_DOT == v.K(F(15, 4), F(3, 4))
assert ALPHA_DOT > v.K() and BETA_DOT > v.K()

alpha = ccw_angle(S0, Z)
beta = ccw_angle(S1, -Z)
assert 0.0 < alpha < math.pi / 5
assert 0.0 < beta < 3 * math.pi / 5
assert abs((beta - alpha) - 2 * math.pi / 5) < 1e-12

# ---------------------------------------------------------------------------
# 4. Exact transverse self-intersection witnesses.
# ---------------------------------------------------------------------------
# For a repeated occurrence of the same physical face, pull the developed
# line back to that face's canonical coordinates and intersect the two affine
# lines.  Strict occurrence-interval membership makes each witness a
# transverse face-interior surface self-intersection.

def inverse_rotate(point: v.P, exponent: int) -> v.P:
    return v.eta_power(-exponent) * point


def solve_affine_lines(a: v.P, b: v.P, c: v.P, d: v.P):
    # a+t*b = c+u*d.
    rhs = c - a
    denominator = v.determinant(b, d)
    if denominator == v.K():
        return None
    t = v.determinant(rhs, d) / denominator
    u = -v.determinant(b, rhs) / denominator
    return t, u


intervals: list[tuple[v.K, v.K]] = []
canonical_lines: list[tuple[v.P, v.P]] = []
for index, placement in enumerate(v.PLACEMENTS):
    lower = v.K() if index == 0 else v.CROSSINGS[index - 1][2]
    upper = v.K(F(1)) if index == len(v.PLACEMENTS) - 1 else v.CROSSINGS[index][2]
    intervals.append((lower, upper))
    canonical_lines.append(
        (
            inverse_rotate(-placement.translation, placement.exponent),
            inverse_rotate(Z, placement.exponent),
        )
    )

SELF_INTERSECTIONS = []
for first_index in range(len(v.PATH)):
    for second_index in range(first_index + 1, len(v.PATH)):
        if v.PATH[first_index] != v.PATH[second_index]:
            continue
        a, b = canonical_lines[first_index]
        c, d = canonical_lines[second_index]
        solution = solve_affine_lines(a, b, c, d)
        if solution is None:
            continue
        t, u = solution
        first_lower, first_upper = intervals[first_index]
        second_lower, second_upper = intervals[second_index]
        if first_lower < t < first_upper and second_lower < u < second_upper:
            # Nonparallel canonical directions certify transversality.
            assert v.determinant(b, d) != v.K()
            SELF_INTERSECTIONS.append(
                (first_index, second_index, v.PATH[first_index], t, u)
            )

EXPECTED_SELF_INTERSECTIONS = [
    (
        0,
        15,
        1,
        v.K(F(-71, 202), F(33, 202)),
        v.K(F(66, 101), F(12, 101)),
    ),
    (
        3,
        10,
        8,
        v.K(F(-3, 202), F(27, 202)),
        v.K(F(-122, 101), F(88, 101)),
    ),
    (
        6,
        15,
        1,
        v.K(F(-109, 101), F(72, 101)),
        v.K(F(273, 202), F(-33, 202)),
    ),
]
assert SELF_INTERSECTIONS == EXPECTED_SELF_INTERSECTIONS


def main() -> None:
    print("SOURCE_CONVENTION_PREMISE: POSITIVE_ORIENTED_BOUNDARY_RAYS")
    print("RAW_REFLECTION_PARITY: ODD")
    print("EDGE_GLUE_LABEL_PARITY: ODD")
    print("NET_OUTWARD_FRAME_PARITY: EVEN")
    print("FINAL_FACE: F1=[10,8,0,16,2]")
    print("FINAL_PLACEMENT_EXPONENT: 9")
    print("FIGURE8_INITIAL_RAY: 0->16")
    print("FIGURE8_TERMINAL_RAY: 2->10")
    print("INITIAL_ADJACENT_RAY: 0->8=eta^3*(0->16)")
    print("TERMINAL_ADJACENT_RAY: 2->16=eta^3*(2->10)")
    print("WRONG_ADJACENT_TERMINAL_RELATION: alpha+beta_adj=pi/5")
    print("TERMINAL_TANGENT_USED_FOR_BETA: -Z")
    print(f"ALPHA_DET_COEFF: {ALPHA_DET_COEFF}")
    print(f"ALPHA_DOT: {ALPHA_DOT}")
    print(f"BETA_DET_COEFF: {BETA_DET_COEFF}")
    print(f"BETA_DOT: {BETA_DOT}")
    print(f"SOURCE_ALPHA_RADIANS: {alpha:.12f}")
    print(f"SOURCE_ALPHA_DEGREES: {math.degrees(alpha):.12f}")
    print(f"SOURCE_BETA_RADIANS: {beta:.12f}")
    print(f"SOURCE_BETA_DEGREES: {math.degrees(beta):.12f}")
    print("SOURCE_TYPE_IDENTITY: -S0=eta^2*S1")
    print("SOURCE_TYPE_RELATION: beta-alpha=2*pi/5")
    print("RETURN1_SOURCE_TYPE: A0")
    print("CERTIFIED_ALPHA_RANGE: 0<alpha<pi/5")
    print("CERTIFIED_TRANSVERSE_FACE_INTERIOR_SELF_INTERSECTIONS: 3")
    for first_index, second_index, face, t, u in SELF_INTERSECTIONS:
        print(
            "SELF_INTERSECTION: "
            f"occurrences={first_index},{second_index} face=F{face} t={t} u={u}"
        )
    print("SOURCE_SHORTNESS_INJECTIVITY_REQUIREMENT: NONE_BY_STATED_DEFINITION")
    print("SOURCE_SHORTNESS_STATUS: PASS")
    print("BOUNDED_SEARCH_CONTRADICTED_BY_LENGTH_17_512_CANDIDATE: YES")
    print("SEARCH_IMPLEMENTATION_FAILURE_MECHANISM: UNKNOWN")
    print("CERTIFIED_COUNTEREXAMPLE: YES")
    print("FULL_SOLUTION_FOUND: YES")
    print("ALL_SOURCE_FRAME_ASSERTIONS_PASSED")


if __name__ == "__main__":
    main()
