"""Compare the Lean graph, face visits and crossed edges with the published proof."""
import ast
from pathlib import Path
import re

root = Path(__file__).resolve().parents[1]
lean = (root / "formalization/DodecahedronWalk.lean").read_text()
proof = (root / "proof/PROBLEM_AND_PROOF.md").read_text()
face_table = proof.split("outward-oriented cyclic face list:", 1)[1].split("This is a closed", 1)[0]
source_faces = [ast.literal_eval(s) for s in re.findall(r"^F\d+\s*= (\[[\d,]+\])", face_table, re.M)]
source_visits = [int(n) for n in re.search(r"develop the face occurrences\s+```text\n([\d, ]+)", proof)[1].split(",")]
source_edges = [(int(a), int(b)) for a,b in re.findall(r"^\d\d edge=(\d+)-(\d+)", proof, re.M)]
assert len(source_faces) == 12 and len(source_visits) == 16 and len(source_edges) == 15
for name, expected in [("faces", source_faces), ("visits", source_visits), ("crossed", source_edges)]:
    literal = re.search(r"^def " + name + r" : .*? := (\[[\d,()\[\]\s]+\])", lean, re.M)[1]
    if ast.literal_eval(literal) != expected:
        raise ValueError(f"Lean {name} differs from the paper's certificate")
print("The twelve faces, sixteen visits and fifteen crossed edges match the proof.")
