# Literature and priority audit: GEO-5000007 core counterexample

**Execution cutoff:** 2026-08-09
**Scope:** only the explicit short source-type-`A0` geodesic on the regular
dodecahedron whose endpoints have graph distance two, and its consequence
that Fuchs's Conjecture 3.2 is false.  The proposed M10/all-length
classification and every global enumeration claim are expressly excluded.

## Bottom line

The authoritative 2021 paper, its official journal copy, DOI metadata, public
correction trail, forward citation record, related arXiv literature, and
public author/bibliography pages were checked through the cutoff date.  No
published or publicly retrievable earlier counterexample to Fuchs's
Conjecture 3.2 was located.  No theorem located implies the exact
source-type-`A0`, graph-distance-two counterexample as a special case.  No
official correction, erratum, retraction, or author update resolving
Conjecture 3.2 was located.

The correct provisional classification is therefore:

```text
ORIGINAL_SOURCE_VERIFIED: YES
OFFICIAL_CORRECTION_OR_RETRACTION_LOCATED: NO
EARLIER_IDENTICAL_COUNTEREXAMPLE_LOCATED: NO
EARLIER_STRONGER_RESULT_IMPLYING_THE_COUNTEREXAMPLE: NO
NOVELTY_CLASSIFICATION: APPARENTLY_NEW_AFTER_DOCUMENTED_SEARCH
NOVELTY_CONFIDENCE: MODERATE
ABSOLUTE_HISTORICAL_PRIORITY_CLAIM: NOT_SUPPORTED
M10_OR_GLOBAL_CLASSIFICATION_AUDITED_HERE: NO
```

This is a priority assessment, not a mathematical audit.  The mathematical
validity of the literal witness is supported separately by exact symbolic
certificates and hostile proof review.

## Exact target and source status

Dmitry Fuchs's paper *Billiard Trajectories in Regular Polygons and Geodesics
on Regular Polyhedra* states Conjecture 3.2 on printed page 515: a short
geodesic of type `A0` beginning at a vertex of a regular dodecahedron should
not end at graph distance two.  The paper says its main results are
conjectures based on computer experimentation.  It was published online on
2021-01-07 in *Arnold Mathematical Journal* 7 (2021), 493--517, DOI
[`10.1007/s40598-020-00170-8`](https://doi.org/10.1007/s40598-020-00170-8).

Primary copies and metadata inspected:

- [Springer article page](https://link.springer.com/article/10.1007/s40598-020-00170-8)
- [Official open PDF hosted by Arnold Mathematical Journal](https://amj.math.stonybrook.edu/pdf-Springer-final/020-0170.pdf)
- [Arnold Mathematical Journal archive](https://armj.math.stonybrook.edu/archive.html)
- [Crossref DOI content record](https://api.crossref.org/works/10.1007/s40598-020-00170-8)
- [OpenAlex DOI record](https://api.openalex.org/works/https://doi.org/10.1007/s40598-020-00170-8)
- [Semantic Scholar DOI record](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1007/s40598-020-00170-8?fields=title,year,authors,citationCount,citations.title,citations.year,citations.externalIds)

The publisher and journal pages contain no correction or erratum notice.
Crossref exposes no update/correction relation, and OpenAlex marks the work
as unretracted.  These facts show that the public bibliographic record is
unamended; they do not by themselves prove that no informal correction or
private communication exists.

## Forward citations and later literature

OpenAlex returned one indexed citing work:

- Vladimir Yu. Protasov, *Simple Closed Geodesics on a Polyhedron*,
  *The Mathematical Intelligencer* 46 (2024), 347--354, DOI
  [`10.1007/s00283-023-10326-x`](https://doi.org/10.1007/s00283-023-10326-x),
  [official Springer PDF](https://link.springer.com/content/pdf/10.1007/s00283-023-10326-x.pdf).

The full text was inspected.  It studies **simple closed geodesics** and cites
Fuchs only as background.  It does not discuss Conjecture 3.2, source type
`A0`, short vertex-to-vertex geodesics, graph distance two, or the present
self-intersecting witness.  It neither contains nor implies the exact
counterexample.

Semantic Scholar returned no indexed forward citations.  The discrepancy is
an ordinary database-coverage difference; neither database exposed a paper
resolving the target conjecture.

The public [UC Davis profile for Dmitry
Fuchs](https://www.math.ucdavis.edu/people/general-profile?fac_id=fuchs), the
[UC Davis retirement research update](https://mathnews.ucdavis.edu/news/life-after-retirement-dmitry-fuchs),
and the [Celebratio complete bibliography](https://celebratio.org/Fuchs_DB/article/941/)
were checked.  The bibliography lists the 2021 paper and later Fuchs work
through 2024, but no later publication correcting or resolving Conjecture
3.2.

## Closest prior art, and why it does not subsume the witness

| Source | Exact contribution | Relation to the target |
|---|---|---|
| D. Fuchs, *Geodesics on a regular dodecahedron*, MPIM Preprint Series 2009 (91) ([archive](https://archive.mpim-bonn.mpg.de/id/eprint/802/)) | Dodecahedral geodesics, with explicit separation between geodesics and the specially qualified non-self-intersecting class. | Predecessor terminology and geometry; it does not state or refute the later Conjecture 3.2. |
| D. Fuchs and E. Fuchs, *Closed geodesics on regular polyhedra*, *Moscow Math. J.* 7 (2007), 265--279, DOI [`10.17323/1609-4514-2007-7-2-265-279`](https://doi.org/10.17323/1609-4514-2007-7-2-265-279) | Classifies closed geodesics on tetrahedra, cubes, octahedra, and icosahedra. | The regular dodecahedron and the later `A0` vertex-to-vertex conjecture are outside its conclusion. |
| D. Fuchs, *Periodic billiard trajectories in regular polygons and closed geodesics on regular polyhedra*, *Geom. Dedicata* 170 (2014), 319--333, DOI [`10.1007/s10711-013-9883-9`](https://doi.org/10.1007/s10711-013-9883-9) | Relates billiard trajectories and closed geodesics; dodecahedral results are preliminary/partial. | No exact `A0`, graph-distance-two counterexample. |
| D. Fuchs, *Geodesics on Regular Polyhedra with Endpoints at the Vertices*, *Arnold Math. J.* 2 (2016), 201--211, DOI [`10.1007/s40598-016-0040-z`](https://doi.org/10.1007/s40598-016-0040-z) | Studies vertex-to-vertex geodesics and relations to closed geodesics on selected regular polyhedra. | Predates Conjecture 3.2 and does not supply the dodecahedral `A0` witness. |
| J. Athreya and D. Aulicino, *A Trajectory from a Vertex to Itself on the Dodecahedron*, *Amer. Math. Monthly* 126 (2019), 161--162, DOI [`10.1080/00029890.2019.1538475`](https://doi.org/10.1080/00029890.2019.1538475), [arXiv:1802.00811](https://arxiv.org/abs/1802.00811) | Proves existence of a dodecahedral trajectory from a vertex back to itself with no intervening vertex. | Endpoint graph distance is zero, not two, and the theorem does not establish the 2021 source-type-`A0` predicate.  It is neither identical nor stronger in the needed direction. |
| V. Protasov, *Simple Closed Geodesics on a Polyhedron* (2024), DOI [`10.1007/s00283-023-10326-x`](https://doi.org/10.1007/s00283-023-10326-x) | Studies simple closed geodesics on polyhedra. | The target is a short vertex-to-vertex geodesic and the certified witness has transverse self-intersections; no implication was found. |

## Exact-formula and terminology search

Searches included the following combinations and variants:

- `Fuchs Conjecture 3.2 dodecahedron geodesic`;
- the exact 2021 paper title with `correction`, `erratum`, `comment`,
  `counterexample`, and `citation`;
- `short geodesic`, `short trajectory`, `straight-line trajectory`,
  `vertex-to-vertex geodesic`, `type A0`, `type A_0`, `graph distance two`,
  `endpoint distance`, `regular dodecahedron`, and `self-intersecting
  geodesic`;
- the distinctive squared-length expression `(307+137 sqrt(5))/2`;
- DOI, author, and problem-number searches across publisher pages, Crossref,
  OpenAlex, Semantic Scholar, arXiv discovery results, institutional
  repositories, author/bibliography pages, and general web search;
- MathOverflow and public problem/discussion discovery searches.

No overlap with the literal 16-face word, exact squared-length expression,
edge-unit length, `A0` endpoint frame,
or graph-distance-two witness was located.  Searches for the bare phrase
“Conjecture 3.2” produce many unrelated conjectures and were not treated as
evidence without source-level matching.

## Census correction boundary

The exact witness has length approximately `17.512`, initial angle within the
printed cutoff, source type `A0`, and endpoint graph distance two.  Thus it
contradicts the zero in the paper's reported length-below-120 table under the
conditions printed there.  No public correction to that table was located.

Priority language must remain neutral about the historical mechanism.  The
available public record does **not** establish whether the original program
omitted a word, used an undocumented filter, misclassified the terminal
frame, or lost the entry during tabulation.  The report may say the published
zero is inconsistent with the exact witness under the printed conditions; it
must not claim a specific source-code defect.

## Public-safe wording

Recommended wording for the manuscript, README, release notes, and any
problem-status notice:

> A documented public-source search through 2026-08-09 found no earlier
> published or publicly retrievable counterexample to Fuchs's Conjecture 3.2
> and no official correction of the corresponding 2021 census cell.  The
> explicit witness is therefore apparently new.  This is not an absolute
> historical-priority claim: unindexed, unpublished, private, or inaccessible
> work may exist.

Optional supporting sentence:

> The only forward citation located in the indexed search, Protasov (2024),
> concerns simple closed geodesics and does not address Conjecture 3.2 or the
> present self-intersecting short vertex-to-vertex witness.

Permitted compact label:

```text
Apparently new after a documented public-source search through 2026-08-09;
novelty confidence moderate; absolute historical priority not claimed.
```

Avoid the following formulations:

- “the first counterexample”;
- “definitively new” or “earliest”;
- “the conjecture was open until this work” without the documented-search
  qualification;
- any claim that the M10/all-length classification has been proved;
- any claim identifying the historical census program's failure mechanism.

## Confidence and unresolved source gaps

**Confidence: moderate.**  The exact source, publisher status, DOI metadata,
public correction trail, public forward citations, closest primary papers,
and author/bibliography pages were checked.  The highly distinctive exact
length and terminology produced no earlier witness.

Confidence is not high because:

1. Full subscription-only MathSciNet and zbMATH cited-by/review networks were
   not available for exhaustive inspection.
2. Search-engine and arXiv indexing can miss recent, poorly OCR'd, or
   differently titled material; direct arXiv API access was not fully
   reliable during this execution, so arXiv was also covered through web and
   OpenAlex discovery.
3. Conference notes, theses, code repositories, private correspondence,
   accepted-but-unindexed papers, and unpublished manuscripts cannot be
   excluded.
4. The original 3,750-entry list and enumeration source code were not
   located.
5. The author and journal editors were not contacted directly.
6. No search can prove a universal negative or establish legal/historical
   priority.

## Final adjudication

```text
OFFICIAL_2021_SOURCE: VERIFIED
PUBLIC_BIBLIOGRAPHIC_RECORD: UNCORRECTED_AND_UNRETRACTED
EXACT_PRIOR_COUNTEREXAMPLE: NOT_LOCATED
STRONGER_PRIOR_RESULT_IMPLYING_EXACT_TARGET: NOT_LOCATED
CLOSEST_LATER_CITATION: PROTASOV_2024_NOT_APPLICABLE
CORE_PRIORITY_STATUS: APPARENTLY_NEW_AFTER_DOCUMENTED_SEARCH
CORE_PRIORITY_CONFIDENCE: MODERATE
RELEASE_LANGUAGE: QUALIFIED_ONLY
GLOBAL_M10_CLASSIFICATION: OUT_OF_SCOPE_AND_NOT_PROMOTED
```
