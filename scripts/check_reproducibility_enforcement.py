"""Report RM-06 lock-enforcement status without claiming promotion readiness.

The checker is read-only. It inspects CI, Docker, manifest source, and the DEC-008
policy record. Exit 0 means local enforcement checks pass; exit 1 means an
artifact is missing/unreadable, a gap remains, or ``--require-enforced`` is
requested without a complete approval record and parity evidence. Exit 2 is usage
error.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from scripts.check_clean_environment_parity import check_parity  # noqa: E402
from scripts.check_reproducibility_locks import parse_lock  # noqa: E402

CI_PATH = Path(".github/workflows/ci.yml")
DOCKER_PATH = Path("Dockerfile")
COMPOSE_PATH = Path("docker-compose.yml")
MANIFEST_PATH = Path("src/crispdm/run_manifest.py")
POLICY_PATH = Path(
    "docs/speckit-recovery/08-implementation-validation/reproducibility-lock-policy-draft.md"
)
LOCK_FILES = (Path("requirements.lock.txt"), Path("requirements-dev.lock.txt"))


def read_text(root: Path, relative: Path) -> tuple[str | None, str | None]:
    path = root / relative
    try:
        return path.read_text(encoding="utf-8"), None
    except Exception as exc:  # noqa: BLE001
        return None, f"unreadable {relative}: {exc}"


def check_lock_files(root: Path) -> tuple[list[str], dict[str, int]]:
    errors: list[str] = []
    counts: dict[str, int] = {}
    for relative in LOCK_FILES:
        path = root / relative
        if not path.is_file():
            errors.append(f"missing lock file: {relative}")
            continue
        pins, invalid = parse_lock(path)
        counts[str(relative)] = len(pins)
        if not pins:
            errors.append(f"no pinned entries in {relative}")
        errors.extend(f"{relative}: {line}" for line in invalid)
    return errors, counts


def check_ci(text: str) -> list[str]:
    gaps: list[str] = []
    if "requirements.lock.txt" not in text:
        gaps.append("CI does not install from requirements.lock.txt")
    if "check_reproducibility_locks.py" not in text:
        gaps.append("CI does not run the lock-file scaffolding check")
    if "pip install -r requirements.txt" in text:
        gaps.append("CI still installs unpinned requirements.txt")
    return gaps


def check_docker(text: str) -> list[str]:
    gaps: list[str] = []
    if "requirements.lock.txt" not in text:
        gaps.append("Dockerfile does not install from requirements.lock.txt")
    if "-r requirements.txt" in text:
        gaps.append("Dockerfile still installs unpinned requirements.txt")
    if "--ignore-installed pillow" in text:
        gaps.append("Dockerfile has an unpinned pillow override")
    return gaps


def check_manifest_capture(text: str) -> list[str]:
    gaps: list[str] = []
    if "get_dependency_lock_hashes" not in text:
        gaps.append("run manifests do not capture dependency lock hashes")
    if "lock_strategy_version" not in text:
        gaps.append("run manifests do not capture lock strategy version")
    if "platform_python" not in text or "platform_system" not in text:
        gaps.append("run manifests do not capture platform identity")
    return gaps


def check_policy(text: str) -> list[str]:
    normalized = text.replace("**", "").replace("`", "")
    gaps: list[str] = []
    required = (
        "Approved as proposed",
        "drelope / project owner",
        "2026-11-28",
        "https://github.com/drelope/equity_screener/actions/runs/46196055241",
        "ddf3817433d3241763322849b551274d397be74f",
        "exact pins plus lock-file SHA-256",
        "Owner-approved lock amendment",
        "224 entries each",
        "fd08d6360a27a976ca57451d25db557b75c7ee484d5a75fd86abd9e296e8c8fa",
        "2026-11-29",
        "No promotion claim",
    )
    for marker in required:
        if marker not in normalized:
            gaps.append(f"reproducibility policy DEC-008 approval record missing {marker}")
    return gaps


def run(root: Path, require_enforced: bool = False) -> dict[str, Any]:
    report: dict[str, Any] = {
        "root": str(root),
        "dec008_approved": False,
        "enforcement_claim": False,
        "promotion_claim": False,
        "gaps": [],
        "errors": [],
        "lock_counts": {},
        "parity_status": "not_checked",
        "status": "failed",
    }
    lock_errors, counts = check_lock_files(root)
    report["errors"].extend(lock_errors)
    report["lock_counts"] = counts
    parity = check_parity(root)
    report["parity_status"] = parity["status"]
    report["errors"].extend(f"Parity: {issue}" for issue in parity["issues"])

    for relative, checker in (
        (CI_PATH, check_ci),
        (DOCKER_PATH, check_docker),
        (MANIFEST_PATH, check_manifest_capture),
        (POLICY_PATH, check_policy),
    ):
        text, error = read_text(root, relative)
        if error:
            report["errors"].append(error)
            continue
        if checker is check_ci:
            report["gaps"].extend(f"CI: {gap}" for gap in checker(text or ""))
        elif checker is check_docker:
            report["gaps"].extend(f"Docker: {gap}" for gap in checker(text or ""))
        elif checker is check_manifest_capture:
            report["gaps"].extend(f"Manifest: {gap}" for gap in checker(text or ""))
        else:
            report["gaps"].extend(f"Policy: {gap}" for gap in checker(text or ""))

    compose_text, compose_error = read_text(root, COMPOSE_PATH)
    if compose_error:
        report["errors"].append(compose_error)
    elif "postgres:17.11@sha256:" in (compose_text or ""):
        report["digest_pinned_postgres"] = True
    else:
        report["gaps"].append("Compose: postgres image is not digest-pinned")

    policy_text, policy_error = read_text(root, POLICY_PATH)
    report["dec008_approved"] = bool(
        policy_text and not policy_error and not check_policy(policy_text)
    )

    if report["errors"]:
        report["status"] = "fail"
    elif report["gaps"]:
        report["status"] = "fail_gaps"
    elif require_enforced and not report["dec008_approved"]:
        report["errors"].append("DEC-008 approval record is incomplete")
        report["status"] = "fail_approval_not_recorded"
    elif require_enforced and report["parity_status"] != "pass_local_parity":
        report["errors"].append("clean-environment parity evidence is not verified")
        report["status"] = "fail_parity_not_verified"
    else:
        report["status"] = "pass_enforced" if require_enforced else "pass_local_enforcement"
        report["enforcement_claim"] = report["dec008_approved"] and (
            report["parity_status"] == "pass_local_parity"
        )
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=PROJECT_ROOT)
    parser.add_argument("--require-enforced", action="store_true")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    report = run(args.root, args.require_enforced)
    if args.json:
        print(json.dumps(report, indent=2, sort_keys=True))
    else:
        print(
            f"status={report['status']} gaps={len(report['gaps'])} errors={len(report['errors'])}"
        )
        for gap in report["gaps"]:
            print(f"GAP: {gap}")
        for error in report["errors"]:
            print(f"ERROR: {error}", file=sys.stderr)
        claim = "true" if report["enforcement_claim"] else "false"
        print(
            f"enforcement_claim={claim}; reproducibility enforcement only, not promotion evidence"
        )
    return 0 if report["status"] in {"pass_local_enforcement", "pass_enforced"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
