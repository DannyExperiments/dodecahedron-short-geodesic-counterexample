# Exact counterexample to Fuchs Conjecture 3.2

## Statement refuted

Fuchs Conjecture 3.2 says that a source-type-`A0` short geodesic on the
regular dodecahedron cannot begin and end at vertices of graph distance two.
The following explicit unfolding refutes it.

## Combinatorial model

Use the following outward-oriented cyclic face list:

```text
F0  = [6,18,4,8,10]
F1  = [10,8,0,16,2]
F2  = [17,16,0,12,1]
F3  = [3,13,2,16,17]
F4  = [5,9,1,12,14]
F5  = [14,12,0,8,4]
F6  = [5,14,4,18,19]
F7  = [3,17,1,9,11]
F8  = [11,9,5,19,7]
F9  = [6,10,2,13,15]
F10 = [19,18,6,15,7]
F11 = [15,13,3,11,7].
```

This is a closed connected `{5,3}` combinatorial sphere: it has 20 vertices,
30 edges, and 12 pentagonal faces; every edge belongs to two faces and every
vertex belongs to three faces.

Begin at vertex `0` in face `F1` and develop the face occurrences

```text
1, 3, 11, 8, 6, 5, 1, 3, 11, 10, 8, 6, 4, 5, 2, 1.
```

Consecutive occurrences share one physical edge. Their fifteen crossed edges
are

```text
2-16, 3-13, 7-11, 5-19, 4-14,
0-8, 2-16, 3-13, 7-15, 7-19,
5-19, 5-14, 12-14, 0-12, 0-16.
```

## Exact development arithmetic

Put

```text
eta = exp(i*pi/5),
phi = (1+sqrt(5))/2,
eta^2 = phi*eta - 1.
```

Represent a developed point as `A+B*eta` with `A,B` in `Q(sqrt(5))`.
Adjacent pentagons are placed by matching their shared edge and choosing the
unique reflected placement whose centroid lies on the opposite side of that
edge. The endpoint displacement from vertex `0` to terminal vertex `2` is

```text
A = 31/2 + (13/2)*sqrt(5),
B = -17 - 8*sqrt(5).
```

Let `S` denote the exact squared length in edge units. Then

```text
S = (307 + 137*sqrt(5))/2
  = 85 + 137*phi.
```

Numerically,

```text
S       = 306.670656458736...,
sqrt(S) = 17.512014631639... .
```

Thus `17.512014631639...` is the edge-unit length, not the squared
edge-unit length.

For a crossed developed edge with endpoints `a,b`, solve

```text
t*Z = a + s*(b-a),
```

where `Z` is the endpoint displacement. The exact solutions are:

```text
00 edge=2-16  t=(-1/2)+(1/4)*sqrt(5)    s=(5/8)+(1/8)*sqrt(5)
01 edge=3-13  t=(7/2)-(3/2)*sqrt(5)     s=-2+sqrt(5)
02 edge=7-11  t=(-5/8)+(3/8)*sqrt(5)    s=(3/8)+(1/8)*sqrt(5)
03 edge=5-19  t=7-3*sqrt(5)             s=-4+2*sqrt(5)
04 edge=4-14  t=(-3/4)+(1/2)*sqrt(5)    s=(1/8)+(1/8)*sqrt(5)
05 edge=0-8   t=(21/2)-(9/2)*sqrt(5)    s=-6+3*sqrt(5)
06 edge=2-16  t=(-7/8)+(5/8)*sqrt(5)    s=(-1/8)+(1/8)*sqrt(5)
07 edge=3-13  t=14-6*sqrt(5)            s=-8+4*sqrt(5)
08 edge=7-15  t=(-15/11)+(10/11)*sqrt(5) s=(-3/11)+(2/11)*sqrt(5)
09 edge=7-19  t=-2+(6/5)*sqrt(5)        s=(-1/2)+(3/10)*sqrt(5)
10 edge=5-19  t=(-17/22)+(15/22)*sqrt(5) s=(1/22)+(3/22)*sqrt(5)
11 edge=5-14  t=-1+(4/5)*sqrt(5)        s=(1/5)*sqrt(5)
12 edge=12-14 t=(-2/11)+(5/11)*sqrt(5)  s=(4/11)+(1/11)*sqrt(5)
13 edge=0-12  t=(2/5)*sqrt(5)           s=(1/2)-(1/10)*sqrt(5)
14 edge=0-16  t=(9/22)+(5/22)*sqrt(5)   s=(7/22)-(1/22)*sqrt(5).
```

Exact sign tests in `Q(sqrt(5))` show that all `t` and `s` lie strictly
between zero and one, and that the `t` values are strictly increasing. A
per-face boundary calculation finds precisely the intended entry and exit
contacts in every occurrence. Thus the straight segment realizes the stated
legal face path and crosses every listed edge in its relative interior.

## Shortness

For every vertex in every developed face occurrence, test collinearity with
the segment by the exact determinant. The only collinear occurrences are

```text
(initial occurrence, vertex 0, parameter 0),
(terminal occurrence, vertex 2, parameter 1).
```

There is no intermediate vertex hit, so the geodesic is short under the
source definition. The image has three transverse self-intersections in face
interiors. Those points are regular surface points: each passage remains
locally straight, and the source definition does not require the geodesic
image to be simple.

## Graph distance

Vertices `0` and `2` are not adjacent, while the one-skeleton contains the
two-edge path

```text
0 - 16 - 2.
```

Their graph distance is therefore exactly two.

## Source type

The first and last developed occurrences are both the outward-oriented face

```text
F1 = [10,8,0,16,2].
```

Figure 8 of the source selects the initial boundary ray

```text
S0 : 0 -> 16
```

and, in the developed terminal occurrence, the terminal boundary ray

```text
S1 : 2 -> 10.
```

The terminal angle uses the reversed terminal tangent `-Z`. Exact sector
determinants put `Z` and `-Z` strictly inside the corresponding pentagonal
corner sectors. The exact ray identity is

```text
-S0 = eta^2*S1.
```

Because `arg(eta^2)=2*pi/5`, the strict branch information gives

```text
beta - alpha = 2*pi/5.
```

The segment is therefore source type `A0`.

## Conclusion

The displayed segment is a short source-type-`A0` dodecahedral geodesic with
endpoints at graph distance two. It is a literal counterexample to Fuchs
Conjecture 3.2.

The finite exact arithmetic is independently replayable in
[`../verification/`](../verification/). No bounded-search completeness claim
is used.
