"""Standalone validator for Logic Pro Pop Punk presets (A-E), TDR Nova XMLs, and 5 Skills."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
PRESETS_DIR = REPO_ROOT / "presets"
SCHEMA_PATH = PRESETS_DIR / "schema" / "chain_preset.schema.json"
SKILLS_DIR = REPO_ROOT / ".agents" / "skills"

EXPECTED_CATEGORIES = {
    "A": ("A_vocal_male_poppunk", "PRESETS_VOCAL_CLEAN.md"),
    "B": ("B_vocal_male_dirty", "PRESETS_VOCAL_DIRTY.md"),
    "C": ("C_guitar_rhythm_poppunk", "PRESETS_GUITAR_RHYTHM.md"),
    "D": ("D_guitar_lead_poppunk", "PRESETS_GUITAR_LEAD.md"),
    "E": ("E_drums_poppunk", "PRESETS_DRUMS.md"),
}

EXPECTED_SKILLS = [
    "logic-chain-vocal-poppunk",
    "logic-chain-vocal-dirty",
    "logic-chain-guitar-rhythm",
    "logic-chain-guitar-lead",
    "logic-chain-drums",
]

FORBIDDEN_DEMO_TERMS = [
    "valhallafutureverb",
    "futureverb",
]

VALID_STAGES = {
    "S0_PREP",
    "S1_CLEANUP",
    "S2_TONE_AMP",
    "S3_DYNAMICS",
    "S4_CHARACTER",
    "S5_DYNAMIC_EQ_DEESS",
    "S6_SPACE_MOD",
    "S7_SAFETY_METER",
}

VALID_INTENSITIES = {
    "classic_organic",
    "modern_punchy",
    "aggressive_easycore",
    "multi_intensity",
}

VALID_CLASSIFICATIONS = {"FIXED", "SOURCE_DEPENDENT", "TASTE"}


def load_authorized_plugin_ids() -> set[str]:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    return set(schema["$defs"]["AuthorizedPluginId"]["enum"])


def validate_slot(
    slot: dict[str, Any],
    authorized_ids: set[str],
    context: str,
    errors: list[str],
) -> None:
    required_keys = {
        "slot_order",
        "stage",
        "plugin_id",
        "plugin_name",
        "logic_menu_path",
        "role",
        "parameters",
    }
    missing = required_keys - set(slot.keys())
    if missing:
        errors.append(f"{context}: missing slot keys {sorted(missing)}")
        return

    if slot["stage"] not in VALID_STAGES:
        errors.append(f"{context}: invalid stage '{slot['stage']}'")

    if slot["plugin_id"] not in authorized_ids:
        errors.append(f"{context}: unauthorized plugin_id '{slot['plugin_id']}'")

    fb = slot.get("fallback_alternative")
    if fb is not None:
        if fb.get("plugin_id") not in authorized_ids:
            errors.append(
                f"{context}: unauthorized fallback plugin_id '{fb.get('plugin_id')}'"
            )

    params = slot.get("parameters", [])
    if not isinstance(params, list) or not params:
        errors.append(f"{context}: parameters must be a non-empty list")
    else:
        for idx, param in enumerate(params):
            for key in ("name", "value", "safe_range", "classification"):
                if key not in param:
                    errors.append(f"{context}.parameters[{idx}]: missing '{key}'")
            if param.get("classification") not in VALID_CLASSIFICATIONS:
                errors.append(
                    f"{context}.parameters[{idx}]: invalid classification '{param.get('classification')}'"
                )

    open_ref = slot.get("open_format_ref")
    if open_ref:
        ref_path = REPO_ROOT / open_ref
        if not ref_path.is_file():
            errors.append(f"{context}: open_format_ref does not exist: {open_ref}")
        else:
            validate_tdr_nova_xml(ref_path, errors)


def validate_tdr_nova_xml(xml_path: Path, errors: list[str]) -> None:
    try:
        tree = ET.parse(xml_path)
        root = tree.getroot()
    except ET.ParseError as exc:
        errors.append(f"XML parse error in {xml_path.relative_to(REPO_ROOT)}: {exc}")
        return

    if root.tag != "TDRNova":
        errors.append(
            f"{xml_path.relative_to(REPO_ROOT)}: expected root tag <TDRNova>, got <{root.tag}>"
        )
    if not root.attrib.get("_preset_name"):
        errors.append(f"{xml_path.relative_to(REPO_ROOT)}: missing _preset_name attribute")
    for band in range(1, 5):
        if f"bandActive_{band}" not in root.attrib:
            errors.append(
                f"{xml_path.relative_to(REPO_ROOT)}: missing bandActive_{band}"
            )


def validate_all_presets() -> list[str]:
    errors: list[str] = []

    if not SCHEMA_PATH.is_file():
        return [f"Missing JSON schema: {SCHEMA_PATH}"]

    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    authorized_ids = load_authorized_plugin_ids()

    # Try jsonschema validation if available in environment
    try:
        import jsonschema  # type: ignore
    except ImportError:
        jsonschema = None

    for req_doc in (
        PRESETS_DIR / "README.md",
        PRESETS_DIR / "TAXONOMY_AND_SETTINGS_GUIDE.md",
        PRESETS_DIR / "open_format" / "IMPORT_GUIDE.md",
    ):
        if not req_doc.is_file() or req_doc.stat().st_size < 200:
            errors.append(f"Missing or empty core documentation: {req_doc.relative_to(REPO_ROOT)}")

    for code, (folder_name, md_name) in EXPECTED_CATEGORIES.items():
        cat_dir = PRESETS_DIR / folder_name
        json_path = cat_dir / "chains.json"
        md_path = cat_dir / md_name

        if not md_path.is_file() or md_path.stat().st_size < 500:
            errors.append(f"Missing or too short Markdown guide: {md_path.relative_to(REPO_ROOT)}")

        if not json_path.is_file():
            errors.append(f"Missing JSON file: {json_path.relative_to(REPO_ROOT)}")
            continue

        raw_text = json_path.read_text(encoding="utf-8")
        lower_raw = raw_text.lower()
        for forbidden in FORBIDDEN_DEMO_TERMS:
            if forbidden in lower_raw:
                errors.append(f"{json_path.relative_to(REPO_ROOT)}: contains forbidden demo term '{forbidden}'")

        try:
            data = json.loads(raw_text)
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {json_path.relative_to(REPO_ROOT)}: {exc}")
            continue

        if jsonschema is not None:
            try:
                jsonschema.validate(instance=data, schema=schema)
            except jsonschema.ValidationError as exc:
                errors.append(
                    f"JSON Schema violation in {json_path.relative_to(REPO_ROOT)}: {exc.message} (path: {list(exc.path)})"
                )

        if data.get("category_code") != code:
            errors.append(f"{json_path.name}: category_code expected '{code}', got '{data.get('category_code')}'")

        variants = data.get("variants", [])
        if len(variants) < 2:
            errors.append(f"{folder_name}: expected at least 2 variants, found {len(variants)}")

        for variant in variants:
            vid = variant.get("id", "unknown")
            if variant.get("intensity") not in VALID_INTENSITIES:
                errors.append(f"{folder_name}/{vid}: invalid intensity '{variant.get('intensity')}'")
            if len(variant.get("troubleshooting", [])) < 5:
                errors.append(f"{folder_name}/{vid}: expected >= 5 troubleshooting items")

            for group_name in ("channels", "fallback_channels"):
                for strip in variant.get(group_name, []):
                    sid = strip.get("strip_id", "unknown")
                    for idx, slot in enumerate(strip.get("slots", [])):
                        validate_slot(
                            slot,
                            authorized_ids,
                            f"{folder_name}/{vid}/{group_name}/{sid}[{idx}]",
                            errors,
                        )

        for bus in data.get("shared_buses", []):
            bid = bus.get("strip_id", "unknown")
            for idx, slot in enumerate(bus.get("slots", [])):
                validate_slot(slot, authorized_ids, f"{folder_name}/shared_buses/{bid}[{idx}]", errors)

        for aux in data.get("shared_aux_sends", []):
            aid = aux.get("aux_id", "unknown")
            for idx, slot in enumerate(aux.get("slots", [])):
                validate_slot(slot, authorized_ids, f"{folder_name}/shared_aux_sends/{aid}[{idx}]", errors)

    # Validate all XML files in presets/open_format/tdr_nova/
    tdr_dir = PRESETS_DIR / "open_format" / "tdr_nova"
    xml_files = sorted(tdr_dir.glob("*.xml")) if tdr_dir.is_dir() else []
    if len(xml_files) < 12:
        errors.append(f"Expected >= 12 TDR Nova XML files in {tdr_dir.relative_to(REPO_ROOT)}, found {len(xml_files)}")
    for xml_file in xml_files:
        validate_tdr_nova_xml(xml_file, errors)

    return errors


def validate_all_skills() -> list[str]:
    errors: list[str] = []
    link_re = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

    for skill_name in EXPECTED_SKILLS:
        skill_file = SKILLS_DIR / skill_name / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"Missing skill file: {skill_file.relative_to(REPO_ROOT)}")
            continue

        text = skill_file.read_text(encoding="utf-8")
        if not text.startswith("---\n"):
            errors.append(f"{skill_name}: SKILL.md missing YAML frontmatter")
            continue

        parts = text.split("---\n", 2)
        if len(parts) < 3:
            errors.append(f"{skill_name}: malformed YAML frontmatter")
            continue

        frontmatter = parts[1]
        if f"name: {skill_name}" not in frontmatter:
            errors.append(f"{skill_name}: frontmatter 'name:' does not match folder name")
        if "description:" not in frontmatter:
            errors.append(f"{skill_name}: frontmatter missing 'description:'")

        # Validate relative markdown links resolve to real files
        for match in link_re.findall(text):
            if match.startswith(("http://", "https://", "#")):
                continue
            target = (skill_file.parent / match).resolve()
            if not target.exists():
                errors.append(
                    f"{skill_name}: broken relative link '{match}' -> {target}"
                )

    return errors


def main() -> int:
    preset_errors = validate_all_presets()
    skill_errors = validate_all_skills()
    all_errors = preset_errors + skill_errors

    if all_errors:
        print(f"VALIDATION FAILED ({len(all_errors)} errors):")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    print("VALIDATION PASSED: 5 preset categories (A-E), 12 TDR Nova XML presets, and 5 Logic chain skills verified.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
