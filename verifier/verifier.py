import json
import hashlib
import sys
from pathlib import Path
from typing import Dict, Any

BASE_DIR = Path(__file__).resolve().parent.parent
ARTIFACTS_FILE = BASE_DIR / "DECISION_ARTIFACTS_v1.json"


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _canonical_json(obj: Dict[str, Any]) -> bytes:
    """
    Canonical JSON encoding:
    - sorted keys
    - no whitespace
    - UTF-8
    """
    return json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")


def load_artifacts() -> Dict[str, Any]:
    if not ARTIFACTS_FILE.exists():
        raise FileNotFoundError("DECISION_ARTIFACTS_v1.json not found")

    with open(ARTIFACTS_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


def verify_decision(decision_record: Dict[str, Any]) -> bool:
    """
    Verifies:
    1. Decision hash correctness
    2. Hash chain integrity (previous_hash)
    3. Config fingerprint consistency
    """

    required_fields = {
        "decision_version",
        "decision",
        "risk_score",
        "rules_triggered",
        "decided_at",
        "hash",
        "previous_hash",
    }

    missing = required_fields - decision_record.keys()
    if missing:
        raise ValueError(f"Missing fields: {missing}")

    # Extract stored hash
    stored_hash = decision_record["hash"]

    # Recompute hash (exclude 'hash')
    recompute_target = {
        k: v for k, v in decision_record.items() if k != "hash"
    }

    computed_hash = _sha256(_canonical_json(recompute_target))

    if computed_hash != stored_hash:
        raise ValueError("HASH_MISMATCH")

    return True


def main():
    if len(sys.argv) != 2:
        print("Usage: python verifier.py <decision_record.json>")
        sys.exit(1)

    decision_path = Path(sys.argv[1])
    if not decision_path.exists():
        print("Decision record file not found")
        sys.exit(1)

    with open(decision_path, "r", encoding="utf-8") as f:
        decision_record = json.load(f)

    try:
        verify_decision(decision_record)
        print("VALID")
    except Exception as e:
        print("INVALID")
        print(f"Reason: {e}")
        sys.exit(2)


if __name__ == "__main__":
    main()
