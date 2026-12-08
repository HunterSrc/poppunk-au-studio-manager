"""Automated tests for Logic Pro Pop Punk presets (A-E), TDR Nova XMLs, and 5 dedicated Skills."""

from __future__ import annotations

import json
import xml.etree.ElementTree as ET
from pathlib import Path

from scripts.validate_presets import (
    EXPECTED_CATEGORIES,
    EXPECTED_SKILLS,
    PRESETS_DIR,
    REPO_ROOT,
    load_authorized_plugin_ids,
    validate_all_presets,
    validate_all_skills,
)


def test_presets_pass_full_schema_and_policy_validation() -> None:
    errors = validate_all_presets()
    assert errors == [], f"Preset validation errors: {errors}"


def test_five_dedicated_skills_pass_validation() -> None:
    errors = validate_all_skills()
    assert errors == [], f"Skill validation errors: {errors}"


def test_zero_trial_demo_plugins_never_appear_in_chain_slots() -> None:
    authorized = load_authorized_plugin_ids()
    assert all("futureverb" not in pid.lower() for pid in authorized)

    for folder_name, _ in EXPECTED_CATEGORIES.values():
        raw = (PRESETS_DIR / folder_name / "chains.json").read_text(encoding="utf-8").lower()
        assert "futureverb" not in raw
        assert "trial" not in raw or "zero_trial" in raw


def test_all_twelve_tdr_nova_xml_files_are_valid_and_referenced() -> None:
    tdr_dir = PRESETS_DIR / "open_format" / "tdr_nova"
    xml_files = sorted(tdr_dir.glob("*.xml"))
    assert len(xml_files) == 12

    referenced_xmls: set[str] = set()
    for folder_name, _ in EXPECTED_CATEGORIES.values():
        data = json.loads((PRESETS_DIR / folder_name / "chains.json").read_text(encoding="utf-8"))
        for variant in data["variants"]:
            for ch in variant["channels"]:
                for slot in ch["slots"]:
                    if "open_format_ref" in slot:
                        referenced_xmls.add(Path(slot["open_format_ref"]).name)
        for bus in data.get("shared_buses", []):
            for slot in bus["slots"]:
                if "open_format_ref" in slot:
                    referenced_xmls.add(Path(slot["open_format_ref"]).name)

    disk_xmls = {p.name for p in xml_files}
    assert disk_xmls == referenced_xmls

    for xml_file in xml_files:
        root = ET.parse(xml_file).getroot()
        assert root.tag == "TDRNova"
        assert root.attrib["bypass_master"] == "Off"


def test_drum_bus_uses_verified_logic_vintage_vca_ssl_and_khs_clipper() -> None:
    drums = json.loads((PRESETS_DIR / "E_drums_poppunk" / "chains.json").read_text(encoding="utf-8"))
    e1 = next(v for v in drums["variants"] if v["id"] == "E1_summing_stack_multitrack")
    bus_master = next(c for c in e1["channels"] if c["strip_id"] == "E1_drum_bus_master")
    slot_names = [s["plugin_name"] for s in bus_master["slots"]]
    slot_ids = [s["plugin_id"] for s in bus_master["slots"]]

    assert any("Vintage VCA" in name for name in slot_names)
    assert "khs-clipper" in slot_ids


def test_guitar_variants_include_both_nam_primary_and_out_of_box_fallback() -> None:
    for folder_name in ("C_guitar_rhythm_poppunk", "D_guitar_lead_poppunk"):
        data = json.loads((PRESETS_DIR / folder_name / "chains.json").read_text(encoding="utf-8"))
        for variant in data["variants"]:
            slots = [s for ch in variant["channels"] for s in ch["slots"]]
            nam_slots = [s for s in slots if s["plugin_id"] == "neural-amp-modeler"]
            assert nam_slots, f"{variant['id']} missing primary NAM slot"
            for ns in nam_slots:
                assert "fallback_alternative" in ns, f"{variant['id']} NAM slot missing fallback_alternative"
                assert ns["fallback_alternative"]["plugin_id"] in {
                    "logic-amp-designer",
                    "voxengo-boogex",
                }


def test_expected_five_skills_count_and_names() -> None:
    assert len(EXPECTED_SKILLS) == 5
    for skill_name in EXPECTED_SKILLS:
        assert (REPO_ROOT / ".agents" / "skills" / skill_name / "SKILL.md").is_file()
