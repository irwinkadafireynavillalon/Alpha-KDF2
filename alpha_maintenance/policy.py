"""Fail-closed policy for automated maintenance changes.

This module only classifies proposed changes. It does not write files, run shell
commands, publish releases, or merge pull requests.
"""
from __future__ import annotations

from fnmatch import fnmatch
from pathlib import PurePosixPath
from typing import Iterable

PROTECTED_PATTERNS = (
    ".env", ".env.*", "**/.env", "**/.env.*",
    "**/secrets/**", "**/*secret*", "**/*credential*",
    "**/*keystore*", "**/*signing*",
    "**/CyberLab/config/**", "**/security/**",
    "**/auth/**", "**/permissions/**",
    ".github/workflows/**",
)
CRITICAL_PATTERNS = (
    "**/core/**", "**/orchestrator/**", "**/orchestrator.py",
    "**/AndroidManifest.xml", "**/*.gradle", "**/*.gradle.kts",
    "**/build.gradle", "**/build.gradle.kts",
)

def _normalise(path: str) -> str:
    raw = str(path).replace("\\", "/").strip()
    p = PurePosixPath(raw)
    if not raw or p.is_absolute() or ".." in p.parts:
        raise ValueError(f"Unsafe repository path: {path!r}")
    return str(p)

def _matches(path: str, patterns: Iterable[str]) -> bool:
    return any(fnmatch(path, pattern) or (
        pattern.startswith("**/") and fnmatch(path, pattern[3:])
    ) for pattern in patterns)

def evaluate_change(paths: Iterable[str], *, authorization_granted: bool = False) -> dict:
    """Return a conservative decision; main-branch writes/merges are never allowed."""
    normalized = sorted({_normalise(p) for p in paths})
    if not normalized:
        return {
            "decision": "reject", "can_stage_branch": False,
            "can_merge": False, "reason": "No changed paths supplied.",
            "paths": [],
        }

    protected = [p for p in normalized if _matches(p, PROTECTED_PATTERNS)]
    critical = [p for p in normalized if _matches(p, CRITICAL_PATTERNS)]

    if protected and not authorization_granted:
        return {
            "decision": "blocked", "can_stage_branch": False,
            "can_merge": False,
            "reason": "Protected files require explicit owner authorization.",
            "protected_paths": protected, "critical_paths": critical,
            "paths": normalized,
        }

    if protected or critical:
        return {
            "decision": "owner_review", "can_stage_branch": True,
            "can_merge": False,
            "reason": "Changes must remain on a separate branch and require owner review before merge.",
            "protected_paths": protected, "critical_paths": critical,
            "paths": normalized,
        }

    return {
        "decision": "pull_request", "can_stage_branch": True,
        "can_merge": False,
        "reason": "Stage on a separate branch; tests and owner review are required before merge.",
        "protected_paths": [], "critical_paths": [],
        "paths": normalized,
    }
