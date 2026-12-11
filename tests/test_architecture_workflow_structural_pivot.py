#!/usr/bin/env python3
"""Adversarial self-check for the accepted cycle-five structural pivot."""

from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tempfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PRESSURE_FLAG = "--architecture-pressure"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


audit = load_module(
    "architecture_workflow_structural_pivot_audit",
    ROOT / "scripts" / "architecture_workflow_audit.py",
)


def cli_help(relative_path: str) -> str:
    return subprocess.run(
        [sys.executable, str(ROOT / relative_path), "--help"],
        text=True,
        capture_output=True,
        check=True,
        timeout=10,
    ).stdout


assert PRESSURE_FLAG in cli_help("scripts/architecture_workflow_pressure.py")
for shared_cli in (
    "scripts/engineering-eval-runner.py",
    "skills/improve-skills/scripts/audit_skills.py",
):
    assert PRESSURE_FLAG not in cli_help(shared_cli), f"architecture pressure leaked into {shared_cli}"
print("OK   only the dedicated CLI exposes architecture pressure")


with tempfile.TemporaryDirectory(prefix="architecture-pivot-handoff.") as raw:
    skills = Path(raw) / "skills"
    architecture = skills / "architecture"
    design = skills / "design"
    architecture.mkdir(parents=True)
    design.mkdir()
    (design / "SKILL.md").write_text(
        "---\nname: design\ndescription: Carrier.\n---\n\n# Design\n",
        encoding="utf-8",
    )
    skill = architecture / "SKILL.md"
    skill.write_text(
        "---\nname: architecture\ndescription: Architecture.\n"
        "allowed-tools: Skill Read\n---\n\n"
        "Make exactly one explicit handoff to `design`.\n"
        "Give the invoked carrier context and an expected return artifact.\n",
        encoding="utf-8",
    )
    error = audit.handoff_contract_error(skill, skills)
    assert "protocol is incomplete" in error, error
print("OK   handoff proof fails when returned-artifact collection is absent")


with tempfile.TemporaryDirectory(prefix="architecture-pivot-identity.") as raw:
    manifest_path = Path(raw) / "subject-evidence-manifest.json"
    evidence_ids = [
        "E1-contract-reference",
        "E2-architecture-carrier",
        "E3-decompose-carrier",
        "E4-implementation-plan-guard",
        "E5-router-rules",
        "E6-registry-budget",
        "E7-docs-inventory-sync",
        "E8-writer-fixture",
        "E9-deterministic-baseline",
        "E10-behavioral-pressure-set",
        "E11-five-pass-verdicts",
    ]
    evidence_ids[1] = evidence_ids[0]
    manifest_path.write_text(
        json.dumps(
            {
                "schema_version": 1,
                "type": "architecture-workflow-v1-subject-evidence-manifest",
                "current_subject_head": "1" * 40,
                "invalidated_subject_heads": ["2" * 40],
                "evidence_ids": evidence_ids,
            }
        ),
        encoding="utf-8",
    )
    try:
        audit.load_subject_evidence_manifest(manifest_path)
    except ValueError as exc:
        assert "evidence inventory" in str(exc)
    else:
        raise AssertionError("duplicate evidence identity was accepted")
print("OK   duplicated evidence identity fails the sole manifest authority")

print("\nArchitecture Workflow structural-pivot adversarial self-check passed.")
