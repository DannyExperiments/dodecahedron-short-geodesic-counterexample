#!/usr/bin/env python3
"""Exact verifier for the GEO-5000007 canonical-frame candidate.

No third-party packages are used.  Arithmetic is exact in
Q(sqrt(5))[eta]/(eta^2-phi*eta+1), eta=exp(i*pi/5).
"""
from __future__ import annotations

import argparse
import hashlib
from collections import deque
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Iterable

EXPECTED_TARGET_PACKET_SHA256 = "de2cd5d033f66f8e5ba44f0ba18b60c6937fae63e441710ffea84a4cc0fa6cd4"


@dataclass(frozen=True)
class K:
    """An exact element a+b*sqrt(5)."""
    a: F = F(0)
    b: F = F(0)

    def __add__(self, other):
        other = to_k(other)
        return K(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __neg__(self):
        return K(-self.a, -self.b)

    def __sub__(self, other):
        return self + (-to_k(other))

    def __rsub__(self, other):
        return to_k(other) - self

    def __mul__(self, other):
        other = to_k(other)
        return K(
            self.a * other.a + 5 * self.b * other.b,
            self.a * other.b + self.b * other.a,
        )

    __rmul__ = __mul__

    def inv(self):
        denominator = self.a * self.a - 5 * self.b * self.b
        if denominator == 0:
            raise ZeroDivisionError
        return K(self.a / denominator, -self.b / denominator)

    def __truediv__(self, other):
        return self * to_k(other).inv()

    def __eq__(self, other):
        try:
            other = to_k(other)
        except Exception:
            return False
        return self.a == other.a and self.b == other.b

    def sign(self) -> int:
        """Exact sign, using irrationality of sqrt(5)."""
        a, b = self.a, self.b
        if a == 0 and b == 0:
            return 0
        if a >= 0 and b >= 0:
            return 1
        if a <= 0 and b <= 0:
            return -1
        comparison = a * a - 5 * b * b
        if a > 0 and b < 0:
            return 1 if comparison > 0 else -1
        if a < 0 and b > 0:
            return 1 if comparison < 0 else -1
        raise AssertionError("unreachable sign case")

    def __lt__(self, other):
        return (self - to_k(other)).sign() < 0

    def __le__(self, other):
        return (self - to_k(other)).sign() <= 0

    def __gt__(self, other):
        return (self - to_k(other)).sign() > 0

    def __ge__(self, other):
        return (self - to_k(other)).sign() >= 0

    def approx(self) -> float:
        return float(self.a) + float(self.b) * (5.0 ** 0.5)

    def __str__(self):
        return f"({self.a})+({self.b})*sqrt(5)"


def to_k(value) -> K:
    if isinstance(value, K):
        return value
    if isinstance(value, F):
        return K(value, F(0))
    if isinstance(value, int):
        return K(F(value), F(0))
    return K(F(value), F(0))


PHI = K(F(1, 2), F(1, 2))


@dataclass(frozen=True)
class P:
    """A plane vector A+B*eta, eta=exp(i*pi/5)."""
    A: K = K()
    B: K = K()

    def __add__(self, other):
        other = to_p(other)
        return P(self.A + other.A, self.B + other.B)

    __radd__ = __add__

    def __neg__(self):
        return P(-self.A, -self.B)

    def __sub__(self, other):
        return self + (-to_p(other))

    def __rsub__(self, other):
        return to_p(other) - self

    def __mul__(self, other):
        other = to_p(other)
        # eta^2 = phi*eta - 1
        return P(
            self.A * other.A - self.B * other.B,
            self.A * other.B + self.B * other.A + PHI * self.B * other.B,
        )

    __rmul__ = __mul__

    def __eq__(self, other):
        try:
            other = to_p(other)
        except Exception:
            return False
        return self.A == other.A and self.B == other.B

    def __str__(self):
        return f"[{self.A}] + [{self.B}]*eta"


def to_p(value) -> P:
    if isinstance(value, P):
        return value
    return P(to_k(value), K())


ETA = P(K(), K(F(1)))
ONE = P(K(F(1)), K())
ZERO = P()


def eta_power(exponent: int) -> P:
    exponent %= 10
    result = ONE
    for _ in range(exponent):
        result = result * ETA
    return result


assert eta_power(5) == -ONE
assert eta_power(10) == ONE


def determinant(z: P, w: P) -> K:
    """Cartesian determinant divided by sin(pi/5), which is positive."""
    return z.A * w.B - z.B * w.A


def norm_squared(z: P) -> K:
    """Exact Euclidean squared norm."""
    return z.A * z.A + z.B * z.B + PHI * z.A * z.B


def centroid(points: Iterable[P]) -> P:
    points = list(points)
    count = len(points)
    return P(
        sum((point.A for point in points), K()) / count,
        sum((point.B for point in points), K()) / count,
    )


# Outward-oriented cyclic faces of a regular dodecahedron.
FACES = [
    [6, 18, 4, 8, 10],
    [10, 8, 0, 16, 2],
    [17, 16, 0, 12, 1],
    [3, 13, 2, 16, 17],
    [5, 9, 1, 12, 14],
    [14, 12, 0, 8, 4],
    [5, 14, 4, 18, 19],
    [3, 17, 1, 9, 11],
    [11, 9, 5, 19, 7],
    [6, 10, 2, 13, 15],
    [19, 18, 6, 15, 7],
    [15, 13, 3, 11, 7],
]

PATH = [1, 3, 11, 8, 6, 5, 1, 3, 11, 10, 8, 6, 4, 5, 2, 1]
START_VERTEX = 0
END_VERTEX = 2


def face_edges(face):
    return [(face[index], face[(index + 1) % 5]) for index in range(5)]


def edge_key(edge):
    return tuple(sorted(edge))


EDGE_FACES = {}
for face_index, face in enumerate(FACES):
    assert len(face) == 5 and len(set(face)) == 5
    for edge in face_edges(face):
        EDGE_FACES.setdefault(edge_key(edge), []).append(face_index)

# Closed {5,3} sphere checks.
assert len(FACES) == 12
assert set().union(*(set(face) for face in FACES)) == set(range(20))
assert len(EDGE_FACES) == 30
assert all(len(incident) == 2 for incident in EDGE_FACES.values())
vertex_faces = {vertex: set() for vertex in range(20)}
vertex_graph = {vertex: set() for vertex in range(20)}
for face_index, face in enumerate(FACES):
    for vertex in face:
        vertex_faces[vertex].add(face_index)
    for a, b in face_edges(face):
        vertex_graph[a].add(b)
        vertex_graph[b].add(a)
assert all(len(vertex_faces[vertex]) == 3 for vertex in range(20))
assert all(len(vertex_graph[vertex]) == 3 for vertex in range(20))
assert 20 - 30 + 12 == 2
seen = {0}
queue = deque([0])
while queue:
    current = queue.popleft()
    for neighbor in vertex_graph[current]:
        if neighbor not in seen:
            seen.add(neighbor)
            queue.append(neighbor)
assert len(seen) == 20


def common_edge(first_face: int, second_face: int):
    common = sorted(set(FACES[first_face]) & set(FACES[second_face]))
    assert len(common) == 2, (first_face, second_face, common)
    edge = tuple(common)
    assert sorted(EDGE_FACES[edge_key(edge)]) == sorted([first_face, second_face])
    return edge


def canonical_coordinate(face_index: int, vertex: int) -> P:
    return eta_power(2 * FACES[face_index].index(vertex))


@dataclass(frozen=True)
class Placement:
    """z(v)=eta^m*c_f(v)+translation."""
    exponent: int
    translation: P

    def at(self, face_index: int, vertex: int) -> P:
        return eta_power(self.exponent) * canonical_coordinate(face_index, vertex) + self.translation


def transition(first_face: int, placement: Placement, second_face: int) -> Placement:
    edge = common_edge(first_face, second_face)
    a, b = edge
    first_difference = canonical_coordinate(first_face, b) - canonical_coordinate(first_face, a)
    second_difference = canonical_coordinate(second_face, b) - canonical_coordinate(second_face, a)
    shifts = [
        shift
        for shift in range(10)
        if eta_power(shift) * second_difference == first_difference
    ]
    assert len(shifts) == 1
    new_exponent = (placement.exponent + shifts[0]) % 10
    point_a = placement.at(first_face, a)
    translation = point_a - eta_power(new_exponent) * canonical_coordinate(second_face, a)
    result = Placement(new_exponent, translation)
    assert result.at(second_face, a) == point_a
    assert result.at(second_face, b) == placement.at(first_face, b)

    # Matching the shared edge and putting the two centroids on opposite sides
    # is exactly the reflected adjacent pentagon.
    edge_vector = placement.at(first_face, b) - point_a
    first_centroid = centroid(placement.at(first_face, v) for v in FACES[first_face])
    second_centroid = centroid(result.at(second_face, v) for v in FACES[second_face])
    side_product = determinant(edge_vector, first_centroid - point_a).sign() * determinant(
        edge_vector, second_centroid - point_a
    ).sign()
    assert side_product < 0
    return result


BASE_PLACEMENT = Placement(0, -canonical_coordinate(PATH[0], START_VERTEX))
PLACEMENTS = [BASE_PLACEMENT]
for index in range(len(PATH) - 1):
    PLACEMENTS.append(transition(PATH[index], PLACEMENTS[-1], PATH[index + 1]))

ENDPOINT = PLACEMENTS[-1].at(PATH[-1], END_VERTEX)
assert ENDPOINT != ZERO

# Graph distance.
distances = {START_VERTEX: 0}
queue = deque([START_VERTEX])
while queue:
    current = queue.popleft()
    for neighbor in vertex_graph[current]:
        if neighbor not in distances:
            distances[neighbor] = distances[current] + 1
            queue.append(neighbor)
assert distances[END_VERTEX] == 2
assert 16 in vertex_graph[START_VERTEX] and END_VERTEX in vertex_graph[16]


def segment_edge_intersection(point_a: P, point_b: P):
    """Solve t*ENDPOINT = point_a + s*(point_b-point_a)."""
    edge_vector = point_b - point_a
    denominator = determinant(ENDPOINT, edge_vector)
    if denominator == K():
        return None
    t = determinant(point_a, edge_vector) / denominator
    s = determinant(point_a, ENDPOINT) / denominator
    return t, s


CROSSINGS = []
previous_t = K()
for index in range(len(PATH) - 1):
    a, b = common_edge(PATH[index], PATH[index + 1])
    point_a = PLACEMENTS[index].at(PATH[index], a)
    point_b = PLACEMENTS[index].at(PATH[index], b)
    intersection = segment_edge_intersection(point_a, point_b)
    assert intersection is not None
    t, s = intersection
    assert K() < t < K(F(1))
    assert K() < s < K(F(1))
    assert previous_t < t
    previous_t = t
    CROSSINGS.append((index, (a, b), t, s))

# In each face occurrence, the line segment has exactly the intended two
# boundary contacts.  At the first/last face, one contact is the endpoint.
for index, (face_index, placement) in enumerate(zip(PATH, PLACEMENTS)):
    hits = []
    for a, b in face_edges(FACES[face_index]):
        intersection = segment_edge_intersection(
            placement.at(face_index, a), placement.at(face_index, b)
        )
        if intersection is None:
            continue
        t, s = intersection
        if K() <= t <= K(F(1)) and K() <= s <= K(F(1)):
            hits.append((t, edge_key((a, b)), s))
    distinct_t = sorted(
        set(t for t, _, _ in hits), key=lambda value: value.approx()
    )
    if index == 0:
        expected_t = [K(), CROSSINGS[0][2]]
    elif index == len(PATH) - 1:
        expected_t = [CROSSINGS[-1][2], K(F(1))]
    else:
        expected_t = [CROSSINGS[index - 1][2], CROSSINGS[index][2]]
    assert distinct_t == expected_t, (index, face_index, distinct_t, expected_t)


def scalar_on_endpoint(vector: P) -> K:
    if ENDPOINT.A != K():
        return vector.A / ENDPOINT.A
    return vector.B / ENDPOINT.B


# Shortness.  Every surface vertex encountered by this face strip is a vertex
# of one of its face occurrences.  Exact collinearity is determinant=0.
COLLINEAR_ROWS = []
for index, (face_index, placement) in enumerate(zip(PATH, PLACEMENTS)):
    for vertex in FACES[face_index]:
        vector = placement.at(face_index, vertex)
        if determinant(ENDPOINT, vector) == K():
            parameter = scalar_on_endpoint(vector)
            COLLINEAR_ROWS.append((index, face_index, vertex, parameter))
            assert not (K() < parameter < K(F(1)))
assert COLLINEAR_ROWS == [
    (0, 1, 0, K()),
    (15, 1, 2, K(F(1))),
]

# Canonical outward-face endpoint-angle frame.
first_face = PATH[0]
start_index = FACES[first_face].index(START_VERTEX)
start_next = FACES[first_face][(start_index + 1) % 5]
start_previous = FACES[first_face][(start_index - 1) % 5]
last_face = PATH[-1]
end_index = FACES[last_face].index(END_VERTEX)
end_next = FACES[last_face][(end_index + 1) % 5]
end_previous = FACES[last_face][(end_index - 1) % 5]

START_FRAME_RAY = PLACEMENTS[0].at(first_face, start_next) - PLACEMENTS[0].at(
    first_face, START_VERTEX
)
START_OTHER_RAY = PLACEMENTS[0].at(first_face, start_previous) - PLACEMENTS[0].at(
    first_face, START_VERTEX
)
END_FRAME_RAY = PLACEMENTS[-1].at(last_face, end_next) - PLACEMENTS[-1].at(
    last_face, END_VERTEX
)
END_OTHER_RAY = PLACEMENTS[-1].at(last_face, end_previous) - PLACEMENTS[-1].at(
    last_face, END_VERTEX
)

# alpha=arg(ENDPOINT)-arg(START_FRAME_RAY),
# beta=arg(-ENDPOINT)-arg(END_FRAME_RAY), with both rays in the 108-degree
# interior corner.  Therefore exp(i(beta-alpha))=(-START_FRAME_RAY)/END_FRAME_RAY.
assert -START_FRAME_RAY == eta_power(2) * END_FRAME_RAY
assert determinant(START_FRAME_RAY, ENDPOINT) > K()
assert determinant(ENDPOINT, START_OTHER_RAY) > K()
assert determinant(END_FRAME_RAY, -ENDPOINT) > K()
assert determinant(-ENDPOINT, END_OTHER_RAY) > K()

# Length in edge-length units; this is included only to expose the packet's
# bounded-result inconsistency under this frame.
SIDE_VECTOR = canonical_coordinate(1, 8) - canonical_coordinate(1, 0)
LENGTH_RATIO_SQUARED = norm_squared(ENDPOINT) / norm_squared(SIDE_VECTOR)
assert LENGTH_RATIO_SQUARED == K(F(307, 2), F(137, 2))
assert LENGTH_RATIO_SQUARED < K(14400)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--target-zip",
        type=Path,
        help="Optional path to GEO-5000007_TARGET_PACKET.zip for archive-hash verification.",
    )
    args = parser.parse_args()

    if args.target_zip is not None:
        actual = sha256(args.target_zip)
        assert actual == EXPECTED_TARGET_PACKET_SHA256, (actual, EXPECTED_TARGET_PACKET_SHA256)
        print(f"TARGET_PACKET_SHA256: {actual}")
        print("TARGET_PACKET_HASH_MATCH: YES")

    print("CANONICAL_FRAME_CANDIDATE: PASS")
    print("FACE_PATH:", " ".join(map(str, PATH)))
    print("CROSSED_EDGES:", " ".join(f"{a}-{b}" for _, (a, b), _, _ in CROSSINGS))
    print(f"START_VERTEX: {START_VERTEX}")
    print(f"END_VERTEX: {END_VERTEX}")
    print(f"GRAPH_DISTANCE: {distances[END_VERTEX]}")
    print(f"FACE_CROSSINGS: {len(CROSSINGS)}")
    print(f"ENDPOINT_A: {ENDPOINT.A}")
    print(f"ENDPOINT_B: {ENDPOINT.B}")
    print("LENGTH_SQUARED_IN_EDGE_UNITS: 85+137*phi = (307+137*sqrt(5))/2")
    print(
        "LENGTH_SQUARED_IN_EDGE_UNITS_APPROX: "
        f"{LENGTH_RATIO_SQUARED.approx():.12f}"
    )
    print(f"LENGTH_IN_EDGE_UNITS: {LENGTH_RATIO_SQUARED.approx() ** 0.5:.12f}")
    print("INTERMEDIATE_VERTEX_HITS: 0")
    print("COLLINEAR_VERTEX_OCCURRENCES: 2 (start and endpoint only)")
    print("CANONICAL_TYPE_RELATION: beta-alpha=2*pi/5")
    print("TYPE_IDENTITY: -START_FRAME_RAY=eta^2*END_FRAME_RAY")
    print("EXACT_CROSSING_TABLE_BEGIN")
    for index, edge, t, s in CROSSINGS:
        print(f"{index:02d} edge={edge[0]}-{edge[1]} t={t} s={s}")
    print("EXACT_CROSSING_TABLE_END")
    print("ALL_EXACT_ASSERTIONS_PASSED")


if __name__ == "__main__":
    main()
