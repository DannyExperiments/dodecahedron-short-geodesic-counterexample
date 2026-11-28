import Std

/-! Combinatorics of the face-labeled unit dodecahedron in the paper. -/
namespace DodecahedronWalk

/-- Vertex numbers are exactly the twenty labels in the proof. -/
abbrev Vertex := Fin 20
abbrev Edge := Vertex × Vertex

/-- The twelve cyclic face boundaries, in their original order F0 through F11. -/
def faces : List (List Vertex) := [
  [6,18,4,8,10], [10,8,0,16,2], [17,16,0,12,1], [3,13,2,16,17],
  [5,9,1,12,14], [14,12,0,8,4], [5,14,4,18,19], [3,17,1,9,11],
  [11,9,5,19,7], [6,10,2,13,15], [19,18,6,15,7], [15,13,3,11,7]
]

def undirected (x y : Vertex) : Edge := if x.val ≤ y.val then (x,y) else (y,x)

/-- Include the closing edge from the last corner back to the first. -/
def boundary : List Vertex → List Edge
  | [] => []
  | x :: xs => (x :: xs).zipWith undirected (xs ++ [x])

abbrev Adj (x y : Vertex) : Prop := undirected x y ∈ faces.flatMap boundary

inductive Walk : Nat → Vertex → Vertex → Prop where
  | nil (x) : Walk 0 x x
  | step {n x y z} : Walk n x y → Adj y z → Walk (n+1) x z

theorem step_0_16 : Adj 0 16 := by decide +kernel
theorem step_16_2 : Adj 16 2 := by decide +kernel
theorem no_edge_0_2 : ¬ Adj 0 2 := by decide +kernel

/-- Two is the minimum over the lengths of all graph walks from 0 to 2. -/
theorem endpoint_distance_two :
    Walk 2 0 2 ∧ ∀ n, Walk n 0 2 → 2 ≤ n := by
  refine ⟨.step (.step (.nil 0) step_0_16) step_16_2, ?_⟩
  intro n h
  cases n with
  | zero => cases h
  | succ n =>
    cases n with
    | zero =>
      cases h with
      | step prev edge =>
        cases prev
        exact (no_edge_0_2 edge).elim
    | succ n => omega

def visits : List Nat := [1,3,11,8,6,5,1,3,11,10,8,6,4,5,2,1]
def crossed : List Edge := [
  (2,16), (3,13), (7,11), (5,19), (4,14), (0,8), (2,16), (3,13),
  (7,15), (7,19), (5,19), (5,14), (12,14), (0,12), (0,16)
]

def shared (i j : Nat) : List Edge :=
  (boundary (faces[i]?.getD [])).filter (boundary (faces[j]?.getD [])).contains

/-- Every consecutive pair of visited faces has exactly the reported edge in
common, with multiplicities and order preserved across the entire itinerary. -/
theorem itinerary : visits.zipWith shared visits.tail = crossed.map ([·]) := by
  decide +kernel

#print axioms endpoint_distance_two
#print axioms itinerary
end DodecahedronWalk
