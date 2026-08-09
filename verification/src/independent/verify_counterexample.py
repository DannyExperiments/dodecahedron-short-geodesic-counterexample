#!/usr/bin/env python3
"""Exact verifier for a type-A0 distance-two short geodesic on a regular dodecahedron.

No floating-point decision is used.  Coordinates lie in Z[zeta_5]; all signs and
intersection-order comparisons are exact in Q(sqrt(5)).
"""
from __future__ import annotations

from collections import defaultdict, deque
from dataclasses import dataclass
from math import sqrt
from typing import Iterable

# ---------- Q(phi), phi=(1+sqrt(5))/2 ----------

@dataclass(frozen=True, slots=True)
class K:
    """a+b*phi, with integer a,b."""
    a: int
    b: int = 0

    def __add__(self, other: "K") -> "K":
        return K(self.a + other.a, self.b + other.b)

    def __sub__(self, other: "K") -> "K":
        return K(self.a - other.a, self.b - other.b)

    def __neg__(self) -> "K":
        return K(-self.a, -self.b)

    def __mul__(self, other: "K") -> "K":
        # phi^2=phi+1
        return K(
            self.a * other.a + self.b * other.b,
            self.a * other.b + self.b * other.a + self.b * other.b,
        )

    def sign(self) -> int:
        """Exact sign in the real embedding phi=(1+sqrt(5))/2."""
        # 2(a+b phi) = A+B sqrt(5), A=2a+b, B=b.
        A = 2 * self.a + self.b
        B = self.b
        if A == 0:
            return (B > 0) - (B < 0)
        if B == 0:
            return (A > 0) - (A < 0)
        if A > 0 and B > 0:
            return 1
        if A < 0 and B < 0:
            return -1
        q = A * A - 5 * B * B
        assert q != 0  # sqrt(5) is irrational unless A=B=0.
        if A > 0:  # B<0: compare A with |B|sqrt(5)
            return 1 if q > 0 else -1
        # A<0<B: compare B sqrt(5) with |A|.
        return -1 if q > 0 else 1

    def real(self) -> float:
        return self.a + self.b * (1.0 + sqrt(5.0)) / 2.0


K0 = K(0)
K1 = K(1)
R = K(-1, 1)  # phi-1 = 2 cos(2pi/5)


@dataclass(frozen=True, slots=True)
class Ratio:
    """Exact quotient n/d in Q(sqrt(5)), normalized to d>0."""
    n: K
    d: K = K1

    def __post_init__(self) -> None:
        s = self.d.sign()
        if s == 0:
            raise ZeroDivisionError
        if s < 0:
            object.__setattr__(self, "n", -self.n)
            object.__setattr__(self, "d", -self.d)

    def compare(self, other: "Ratio") -> int:
        return (self.n * other.d - other.n * self.d).sign()

    def __lt__(self, other: "Ratio") -> bool:
        return self.compare(other) < 0

    def __eq__(self, other: object) -> bool:
        return isinstance(other, Ratio) and self.compare(other) == 0

    def real(self) -> float:
        return self.n.real() / self.d.real()


ZERO_RATIO = Ratio(K0)
ONE_RATIO = Ratio(K1)


def in_unit_interval(x: Ratio, *, strict_left: bool = False, strict_right: bool = False) -> bool:
    left = x.compare(ZERO_RATIO)
    right = x.compare(ONE_RATIO)
    return (left > 0 if strict_left else left >= 0) and (right < 0 if strict_right else right <= 0)


# ---------- Z[zeta_5], polynomial basis 1,z,z^2,z^3 ----------

Z = tuple[int, int, int, int]
Z0: Z = (0, 0, 0, 0)
Z1: Z = (1, 0, 0, 0)


def zadd(x: Z, y: Z) -> Z:
    return tuple(a + b for a, b in zip(x, y))  # type: ignore[return-value]


def zsub(x: Z, y: Z) -> Z:
    return tuple(a - b for a, b in zip(x, y))  # type: ignore[return-value]


def zneg(x: Z) -> Z:
    return tuple(-a for a in x)  # type: ignore[return-value]


def mul_zeta(x: Z) -> Z:
    a0, a1, a2, a3 = x
    # zeta^4=-(1+zeta+zeta^2+zeta^3)
    return (-a3, a0 - a3, a1 - a3, a2 - a3)


def zrot(x: Z, k: int) -> Z:
    for _ in range(k % 5):
        x = mul_zeta(x)
    return x


def zconj(x: Z) -> Z:
    # zeta -> zeta^-1=zeta^4.
    a0, a1, a2, a3 = x
    return (a0 - a1, -a1, -a1 + a3, -a1 + a2)


def unit_mul(x: Z, sign: int, k: int) -> Z:
    y = zrot(x, k)
    return y if sign == 1 else zneg(y)


P = tuple(zrot(Z1, k) for k in range(5))
SIDE_SUM = tuple(zadd(P[i], P[(i + 1) % 5]) for i in range(5))
# R_i(z)=p_i+p_{i+1} + v_i*conj(z), v_i=-zeta^(2i+1).
REFLECTION_UNIT = tuple((-1, (2 * i + 1) % 5) for i in range(5))


def xy(x: Z) -> tuple[K, K]:
    """Write x=X+Y*zeta, X,Y in Z[phi]."""
    c0, c1, c2, c3 = x
    X = K(c0 - c2 + c3, -c3)
    Y = K(c1 - c2 + c3, c2 - c3)
    return X, Y


def det(x: Z, y: Z) -> K:
    """Oriented area divided by Im(zeta)>0."""
    X, Y = xy(x)
    U, V = xy(y)
    return X * V - Y * U


def norm_sq(x: Z) -> K:
    X, Y = xy(x)
    return X * X + R * X * Y + Y * Y


# g(z)=u*(z if eps=0 else conj(z))+translation, u=sign*zeta^k.
Geom = tuple[int, int, int, Z]
IDENTITY: Geom = (0, 1, 0, Z0)


def compose_reflection(g: Geom, i: int) -> Geom:
    eps, sign, k, translation = g
    v_sign, v_k = REFLECTION_UNIT[i]
    if eps == 0:
        return (
            1,
            sign * v_sign,
            (k + v_k) % 5,
            zadd(unit_mul(SIDE_SUM[i], sign, k), translation),
        )
    return (
        0,
        sign * v_sign,
        (k - v_k) % 5,
        zadd(unit_mul(zconj(SIDE_SUM[i]), sign, k), translation),
    )


def image(g: Geom, j: int) -> Z:
    eps, sign, k, translation = g
    q = zconj(P[j]) if eps else P[j]
    return zadd(unit_mul(q, sign, k), translation)


def polygon(g: Geom) -> tuple[Z, ...]:
    return tuple(image(g, j) for j in range(5))


# ---------- Oriented dodecahedral combinatorics ----------

FACES: tuple[tuple[int, ...], ...] = (
    (0, 19, 3, 2, 1),
    (0, 10, 11, 18, 19),
    (0, 1, 8, 9, 10),
    (1, 2, 6, 7, 8),
    (2, 3, 4, 5, 6),
    (3, 19, 18, 17, 4),
    (4, 17, 16, 15, 5),
    (5, 15, 14, 7, 6),
    (7, 14, 13, 9, 8),
    (9, 13, 12, 11, 10),
    (11, 12, 16, 17, 18),
    (12, 13, 14, 15, 16),
)

EDGE_FACES: dict[frozenset[int], list[int]] = defaultdict(list)
for face_id, face in enumerate(FACES):
    for j in range(5):
        EDGE_FACES[frozenset((face[j], face[(j + 1) % 5]))].append(face_id)
assert len(EDGE_FACES) == 30 and all(len(ids) == 2 for ids in EDGE_FACES.values())

FACE_BY_SET = {frozenset(face): i for i, face in enumerate(FACES)}


def next_labels(labels: tuple[int, ...], i: int) -> tuple[int, ...]:
    a, b = labels[i], labels[(i + 1) % 5]
    adjacent_ids = EDGE_FACES[frozenset((a, b))]
    current_id = FACE_BY_SET[frozenset(labels)]
    next_id = next(fid for fid in adjacent_ids if fid != current_id)
    cycle = FACES[next_id]
    ia = cycle.index(a)
    if cycle[(ia + 1) % 5] == b:
        long_path = [a] + [cycle[(ia - k) % 5] for k in range(1, 4)] + [b]
    else:
        assert cycle[(ia - 1) % 5] == b
        long_path = [a] + [cycle[(ia + k) % 5] for k in range(1, 4)] + [b]
    result: list[int | None] = [None] * 5
    result[i] = a
    result[(i + 1) % 5] = b
    for k in range(1, 4):
        result[(i - k) % 5] = long_path[k]
    answer = tuple(int(v) for v in result)
    assert frozenset(answer) == frozenset(cycle)
    return answer


def graph_distance(start: int, target: int) -> tuple[int, tuple[int, ...]]:
    adjacency: dict[int, set[int]] = defaultdict(set)
    for edge in EDGE_FACES:
        a, b = tuple(edge)
        adjacency[a].add(b)
        adjacency[b].add(a)
    queue = deque([(start, (start,))])
    seen = {start}
    while queue:
        v, path = queue.popleft()
        if v == target:
            return len(path) - 1, path
        for w in sorted(adjacency[v]):
            if w not in seen:
                seen.add(w)
                queue.append((w, path + (w,)))
    raise AssertionError("disconnected graph")


# ---------- Literal counterexample ----------

START_LABELS = FACES[0]
START_LOCAL_INDEX = 0
START_VERTEX = START_LABELS[START_LOCAL_INDEX]  # 0
S = P[START_LOCAL_INDEX]

WORD = (1, 3, 0, 2, 4, 1, 3, 0, 3, 2, 1, 0, 4, 3, 2)
EXPECTED_FACE_IDS = (0, 5, 6, 11, 8, 2, 0, 5, 6, 7, 11, 8, 9, 2, 1, 0)
EXPECTED_CROSSED_EDGES = (
    (19, 3), (4, 17), (16, 15), (14, 13), (9, 8),
    (1, 0), (19, 3), (4, 17), (15, 5), (14, 15),
    (13, 14), (9, 13), (10, 9), (0, 10), (19, 0),
)
EXPECTED_FINAL_LABELS = (2, 3, 19, 0, 1)
EXPECTED_ENDPOINT_LOCAL_INDEX = 1
EXPECTED_ENDPOINT_VERTEX = 3
T: Z = (4, 12, 16, 9)

# Exact equivalence certificate for the canonical repository encoding.  The
# independently written verifier uses different vertex/face labels and a
# circumradius-one pentagon, but it describes the same physical developed
# segment.  Each tuple entry maps an index in this file to the canonical label.
CANONICAL_VERTEX_RELABELING = (
    0, 8, 10, 2, 13, 15, 6, 18, 4, 14,
    12, 1, 9, 5, 19, 7, 11, 3, 17, 16,
)
CANONICAL_FACE_RELABELING = (1, 2, 5, 0, 9, 3, 11, 10, 6, 4, 7, 8)
CANONICAL_FACES = (
    (6, 18, 4, 8, 10),
    (10, 8, 0, 16, 2),
    (17, 16, 0, 12, 1),
    (3, 13, 2, 16, 17),
    (5, 9, 1, 12, 14),
    (14, 12, 0, 8, 4),
    (5, 14, 4, 18, 19),
    (3, 17, 1, 9, 11),
    (11, 9, 5, 19, 7),
    (6, 10, 2, 13, 15),
    (19, 18, 6, 15, 7),
    (15, 13, 3, 11, 7),
)
CANONICAL_FACE_PATH = (1, 3, 11, 8, 6, 5, 1, 3, 11, 10, 8, 6, 4, 5, 2, 1)
CANONICAL_CROSSED_EDGES = (
    (2, 16), (3, 13), (7, 11), (5, 19), (4, 14),
    (0, 8), (2, 16), (3, 13), (7, 15), (7, 19),
    (5, 19), (5, 14), (12, 14), (0, 12), (0, 16),
)

# Raw exact determinant quotients.  Each K pair means a+b*phi.
EXPECTED_T_U = (
    (((3, -1), (4, 12)), ((-1, 2), (4, 12))),
    (((2, 1), (7, 11)), ((6, 8), (7, 11))),
    (((5, 0), (4, 12)), ((0, 5), (4, 12))),
    (((4, 2), (7, 11)), ((5, 5), (7, 11))),
    (((7, 1), (4, 12)), ((1, 8), (4, 12))),
    (((6, 3), (7, 11)), ((4, 2), (7, 11))),
    (((9, 2), (4, 12)), ((2, 11), (4, 12))),
    (((8, 4), (7, 11)), ((3, -1), (7, 11))),
    (((-5, 10), (7, 6)), ((-1, 2), (7, 6))),
    (((-4, 8), (5, 5)), ((6, 3), (5, 5))),
    (((-2, 9), (7, 6)), ((1, 3), (7, 6))),
    (((-1, 7), (5, 5)), ((4, 2), (5, 5))),
    (((1, 8), (7, 6)), ((3, 4), (7, 6))),
    (((2, 6), (5, 5)), ((2, 1), (5, 5))),
    (((4, 7), (7, 6)), ((5, 5), (7, 6))),
)


def ratio_from_raw(raw: tuple[tuple[int, int], tuple[int, int]]) -> Ratio:
    return Ratio(K(*raw[0]), K(*raw[1]))


def edge_intersections(g: Geom, D: Z, previous_t: Ratio) -> list[tuple[Ratio, Ratio, int]]:
    points = polygon(g)
    hits: list[tuple[Ratio, Ratio, int]] = []
    for i in range(5):
        A = points[i]
        B = points[(i + 1) % 5]
        E = zsub(B, A)
        denominator = det(D, E)
        if denominator.sign() == 0:
            # Parallel is harmless only if the trajectory is not supported on this edge.
            assert det(zsub(A, S), D).sign() != 0
            continue
        t = Ratio(det(zsub(A, S), E), denominator)
        u = Ratio(det(zsub(A, S), D), denominator)
        if t.compare(previous_t) > 0 and in_unit_interval(t) and in_unit_interval(u):
            hits.append((t, u, i))
    hits.sort(key=lambda item: RatioSortKey(item[0]))
    return hits


class RatioSortKey:
    __slots__ = ("value",)

    def __init__(self, value: Ratio) -> None:
        self.value = value

    def __lt__(self, other: "RatioSortKey") -> bool:
        return self.value < other.value


def globally_oriented_neighbor(labels: tuple[int, ...], local_index: int, direction: int) -> int:
    """Local index of next (+1) or previous (-1) vertex in the fixed face orientation."""
    face = FACES[FACE_BY_SET[frozenset(labels)]]
    label = labels[local_index]
    pos = face.index(label)
    neighbor_label = face[(pos + direction) % 5]
    return labels.index(neighbor_label)


def verify() -> None:
    g = IDENTITY
    labels = START_LABELS
    D = zsub(T, S)
    previous_t = ZERO_RATIO
    collinear_vertices: list[tuple[int, int, int, Z]] = []
    crossing_rows: list[tuple[int, int, tuple[int, int], float, float]] = []

    for step in range(len(WORD) + 1):
        face_id = FACE_BY_SET[frozenset(labels)]
        assert face_id == EXPECTED_FACE_IDS[step]

        points = polygon(g)
        for j, point in enumerate(points):
            if det(D, zsub(point, S)).sign() == 0:
                collinear_vertices.append((step, j, labels[j], point))

        if step == len(WORD):
            break

        expected_i = WORD[step]
        expected_edge = EXPECTED_CROSSED_EDGES[step]
        assert (labels[expected_i], labels[(expected_i + 1) % 5]) == expected_edge

        hits = edge_intersections(g, D, previous_t)
        assert hits, f"no exit at step {step + 1}"
        minimum_t = hits[0][0]
        minimum_hits = [hit for hit in hits if hit[0] == minimum_t]
        assert len(minimum_hits) == 1, f"vertex/multiple-edge exit at step {step + 1}"
        t, u, actual_i = minimum_hits[0]
        assert actual_i == expected_i
        assert t.compare(ONE_RATIO) < 0
        assert in_unit_interval(u, strict_left=True, strict_right=True)

        expected_t = ratio_from_raw(EXPECTED_T_U[step][0])
        expected_u = ratio_from_raw(EXPECTED_T_U[step][1])
        assert t == expected_t and u == expected_u
        crossing_rows.append((step + 1, actual_i, expected_edge, t.real(), u.real()))

        previous_t = t
        g = compose_reflection(g, actual_i)
        labels = next_labels(labels, actual_i)

    # Endpoint and final face.
    assert labels == EXPECTED_FINAL_LABELS
    assert g == (1, -1, 0, (3, 11, 15, 8))
    final_points = polygon(g)
    assert final_points[EXPECTED_ENDPOINT_LOCAL_INDEX] == T
    assert labels[EXPECTED_ENDPOINT_LOCAL_INDEX] == EXPECTED_ENDPOINT_VERTEX

    # No exit occurs between the last listed crossing and t=1.  At t=1 the
    # two incident terminal edges meet at T, which is allowed as the endpoint.
    final_hits = edge_intersections(g, D, previous_t)
    assert final_hits
    terminal_t = final_hits[0][0]
    assert terminal_t == ONE_RATIO
    terminal_hits = [hit for hit in final_hits if hit[0] == terminal_t]
    assert len(terminal_hits) == 2
    assert {hit[2] for hit in terminal_hits} == {0, 1}

    # Every possible vertex hit on this legal face strip is represented by a
    # vertex of one of these 16 developed pentagons.  Exact determinant zero
    # occurs only at the two endpoints.
    assert collinear_vertices == [
        (0, START_LOCAL_INDEX, START_VERTEX, S),
        (15, EXPECTED_ENDPOINT_LOCAL_INDEX, EXPECTED_ENDPOINT_VERTEX, T),
    ]

    distance, graph_path = graph_distance(START_VERTEX, EXPECTED_ENDPOINT_VERTEX)
    assert distance == 2 and graph_path == (0, 19, 3)

    # The label map preserves every outward-oriented face cycle (up to cyclic
    # rotation), sends the full face itinerary and every crossed physical edge
    # to the canonical certificate, and sends 0-19-3 to 0-16-2.
    assert len(set(CANONICAL_VERTEX_RELABELING)) == len(CANONICAL_VERTEX_RELABELING)
    for face_id, face in enumerate(FACES):
        mapped = tuple(CANONICAL_VERTEX_RELABELING[v] for v in face)
        canonical = CANONICAL_FACES[CANONICAL_FACE_RELABELING[face_id]]
        assert any(
            mapped == canonical[shift:] + canonical[:shift]
            for shift in range(len(canonical))
        )
    assert tuple(
        CANONICAL_FACE_RELABELING[face_id] for face_id in EXPECTED_FACE_IDS
    ) == CANONICAL_FACE_PATH
    assert tuple(
        tuple(
            sorted(
                (CANONICAL_VERTEX_RELABELING[a], CANONICAL_VERTEX_RELABELING[b])
            )
        )
        for a, b in EXPECTED_CROSSED_EDGES
    ) == CANONICAL_CROSSED_EDGES
    assert tuple(CANONICAL_VERTEX_RELABELING[v] for v in graph_path) == (0, 16, 2)

    # Endpoint-angle class.  On each oriented face, alpha/beta are measured
    # from its forward boundary ray to the outgoing/incoming geodesic ray.
    start_next = globally_oriented_neighbor(START_LABELS, START_LOCAL_INDEX, +1)
    start_prev = globally_oriented_neighbor(START_LABELS, START_LOCAL_INDEX, -1)
    e_start = zsub(P[start_next], S)
    e_start_other = zsub(P[start_prev], S)
    assert det(e_start, D).sign() > 0
    assert det(D, e_start_other).sign() > 0

    end_next = globally_oriented_neighbor(labels, EXPECTED_ENDPOINT_LOCAL_INDEX, +1)
    end_prev = globally_oriented_neighbor(labels, EXPECTED_ENDPOINT_LOCAL_INDEX, -1)
    e_end = zsub(final_points[end_next], T)
    e_end_other = zsub(final_points[end_prev], T)
    incoming = zneg(D)
    assert det(e_end, incoming).sign() > 0
    assert det(incoming, e_end_other).sign() > 0

    # e_end=(-zeta^4)e_start.  Since -zeta^4 has argument 3*pi/5,
    # beta-alpha = pi - 3*pi/5 = 2*pi/5 exactly.
    assert e_end == unit_mul(e_start, -1, 4)

    length_sq = norm_sq(D)
    assert length_sq == K(118, 189)
    pentagon_side_sq = norm_sq(zsub(P[1], P[0]))
    assert pentagon_side_sq == K(3, -1)
    edge_normalized_length_sq = Ratio(length_sq, pentagon_side_sq)
    assert edge_normalized_length_sq == Ratio(K(85, 137))

    print("FIELD: Q(sqrt(5)) / Z[zeta_5] exact arithmetic")
    print("FACE_PATH: " + " -> ".join(str(fid) for fid in EXPECTED_FACE_IDS))
    print("LOCAL_REFLECTION_WORD: " + " ".join(map(str, WORD)))
    print(f"LEGAL_EDGE_CROSSINGS: {len(crossing_rows)}/{len(WORD)} PASS")
    print("CROSSING_PARAMETERS_STRICTLY_INCREASING: PASS")
    print("EVERY_CROSSING_IN_EDGE_INTERIOR: PASS")
    print("NO_INTERMEDIATE_VERTEX: PASS")
    print(f"ENDPOINT_VERTEX: {EXPECTED_ENDPOINT_VERTEX}")
    print(f"GRAPH_DISTANCE: {distance} via {'-'.join(map(str, graph_path))}")
    print("ENDPOINT_RAY_ROTATION: 3*pi/5")
    print("TYPE_A0: beta-alpha=2*pi/5 PASS")
    print("WITNESS_RELATION_TO_CANONICAL: SAME_PHYSICAL_WITNESS_UNDER_RELABELING")
    print(
        "CANONICAL_VERTEX_RELABELING: "
        + " ".join(
            f"{source}->{target}"
            for source, target in enumerate(CANONICAL_VERTEX_RELABELING)
        )
    )
    print("CANONICAL_FACE_PATH_MATCH: PASS")
    print("CANONICAL_CROSSED_EDGES_MATCH: PASS")
    print("RAW_COORDINATE_LENGTH_SQUARED: 118+189*phi = (425+189*sqrt(5))/2")
    print(f"RAW_COORDINATE_LENGTH_APPROX: {sqrt(length_sq.real()):.15f}")
    print("PENTAGON_SIDE_SQUARED_IN_RAW_COORDINATES: 3-phi = (5-sqrt(5))/2")
    print(
        "EDGE_NORMALIZED_LENGTH_SQUARED: "
        "85+137*phi = (307+137*sqrt(5))/2"
    )
    print(
        "EDGE_NORMALIZED_LENGTH_APPROX: "
        f"{sqrt(edge_normalized_length_sq.real()):.12f}"
    )
    print("COUNTEREXAMPLE_CERTIFIED: YES")


if __name__ == "__main__":
    verify()
