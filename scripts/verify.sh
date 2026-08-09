#!/usr/bin/env bash
set -euo pipefail

export PYTHONDONTWRITEBYTECODE=1

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
tmp_root="$(mktemp -d)"
trap 'rm -rf "$tmp_root"' EXIT

python3 -B "$repo_root/verification/src/canonical/verify_candidate.py" \
  > "$tmp_root/canonical_candidate.txt"
diff -u \
  "$repo_root/verification/logs/canonical_candidate_expected.txt" \
  "$tmp_root/canonical_candidate.txt"

python3 -B "$repo_root/verification/src/canonical/verify_source_frame.py" \
  > "$tmp_root/canonical_source_frame.txt"
diff -u \
  "$repo_root/verification/logs/canonical_source_frame_expected.txt" \
  "$tmp_root/canonical_source_frame.txt"

python_version="$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
python_ok="$(python3 -c 'import sys; print(int(sys.version_info >= (3, 10)))')"
if [[ "$python_ok" == "1" ]]; then
  python3 -B "$repo_root/verification/src/independent/verify_counterexample.py" \
    > "$tmp_root/independent.txt"
  diff -u \
    "$repo_root/verification/logs/independent_expected.txt" \
    "$tmp_root/independent.txt"
  echo "SAME_WITNESS_RELABELING_REPLAY: PASS (Python $python_version)"
else
  echo "SAME_WITNESS_RELABELING_REPLAY: SKIPPED_REQUIRES_PYTHON_3_10 (found Python $python_version)"
fi

python3 -B "$repo_root/scripts/verify_repository.py"
echo "ALL_AVAILABLE_REPLAY_CHECKS_PASS"
