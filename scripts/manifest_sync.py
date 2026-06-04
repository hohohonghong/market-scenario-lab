"""Optional helpers for synchronizing an external product manifest.

The standalone project does not require a product app. These helpers are
retained so downstream systems can overlay active-bundle metadata onto a
scenario manifest without making the core research pipeline depend on that app.
"""

from __future__ import annotations

import json
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PRODUCT_MANIFEST_PATH = PROJECT_ROOT / "external_product" / "outputs" / "latest_manifest.json"
PRODUCT_MANIFEST_PATH = DEFAULT_PRODUCT_MANIFEST_PATH


def _read_json(path: Path) -> dict:
    if not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return {}
    return payload if isinstance(payload, dict) else {}


def _scenario_manifest_path(raw_path: object) -> str | None:
    if not raw_path:
        return None
    text = str(raw_path).replace("\\", "/")
    if text.startswith("../") or Path(text).is_absolute():
        return text
    return "../" + text


def _artifact_name(raw_path: object) -> str | None:
    if not raw_path:
        return None
    return Path(str(raw_path).replace("\\", "/")).name


def sync_active_product_from_manifest(
    scenario_manifest: dict,
    product_manifest_path: Path | None = None,
) -> dict:
    """Overlay external product-bundle fields onto a scenario latest manifest.

    Scenario-only refreshes update market-state fields, but the user-facing
    dashboard contract may still need to point at a gated product active bundle.
    This keeps stale legacy product runs from reappearing in the scenario
    manifest.
    """

    product_manifest = _read_json(product_manifest_path or PRODUCT_MANIFEST_PATH)
    active_bundle = product_manifest.get("active_bundle", {}) if isinstance(product_manifest, dict) else {}
    if not isinstance(active_bundle, dict):
        active_bundle = {}

    product_run = product_manifest.get("active_product_run") or active_bundle.get("product_run")
    if not product_run:
        return scenario_manifest

    updated = dict(scenario_manifest)
    previous_run = updated.get("active_product_run")
    if previous_run and previous_run != product_run:
        updated["legacy_product_run"] = previous_run
        updated["legacy_product_note"] = (
            "Superseded by an external product manifest active bundle; "
            "do not use this legacy run as product recommendation evidence."
        )

    artifacts = product_manifest.get("artifacts", {})
    if not isinstance(artifacts, dict):
        artifacts = {}

    sensitivity_path = artifacts.get("assetScenarioSensitivity") or f"external_product/outputs/processed/asset_scenario_sensitivity_{product_run}.csv"
    summary_path = f"external_product/outputs/reports/asset_scenario_sensitivity_summary_{product_run}.md"
    qa_path = artifacts.get("recommendationStatusQa")

    updated.update(
        {
            "active_product_run": product_run,
            "active_product_summary": _artifact_name(summary_path),
            "active_product_summary_path": _scenario_manifest_path(summary_path),
            "active_product_sensitivity": _artifact_name(sensitivity_path),
            "active_product_sensitivity_path": _scenario_manifest_path(sensitivity_path),
            "active_product_scenario_vector": artifacts.get("scenarioVector"),
            "active_product_recommendation_status_qa": _artifact_name(qa_path),
            "active_product_recommendation_status_qa_path": _scenario_manifest_path(qa_path),
            "active_product_manifest_path": _scenario_manifest_path(product_manifest_path or PRODUCT_MANIFEST_PATH),
            "active_product_manifest_basis": str(product_manifest_path or PRODUCT_MANIFEST_PATH),
        }
    )
    return updated
