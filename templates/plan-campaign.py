"""Validate and export an authored campaign plan. Python 3.9+.

This helper is intentionally deterministic: it validates authored data and writes
planning/production handoff files, but it does not invent strategy, dates, copy,
evidence, approvals, assets, or provider results.
"""
from __future__ import annotations

import argparse
import csv
import datetime as _dt
import json
import math
import re
import shutil
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

try:
    from zoneinfo import ZoneInfo, ZoneInfoNotFoundError, available_timezones
except ImportError:  # pragma: no cover - Python 3.9 normally supplies zoneinfo
    ZoneInfo = None  # type: ignore

    class ZoneInfoNotFoundError(Exception):
        pass


SCHEMA_VERSION = 1
ID_PATTERN = re.compile(r"[A-Za-z][A-Za-z0-9-]{0,62}\Z")
DATE_PATTERN = re.compile(r"\d{4}-\d{2}-\d{2}\Z")
LANGUAGE_PATTERN = re.compile(r"[A-Za-z]{2,8}(?:-[A-Za-z0-9]{1,8})*\Z")
RESERVED_NAMES = {
    "CON",
    "AUX",
    "NUL",
    "PRN",
    *(f"COM{i}" for i in range(10)),
    *(f"LPT{i}" for i in range(10)),
}
PLACEMENT_FORMATS = {"image", "carousel", "reel", "story"}
PLACEMENT_STATUSES = {"draft", "review", "approved", "blocked"}
STILL_FORMATS = {"image", "carousel", "story"}


class CampaignError(ValueError):
    """Raised for malformed campaign input or an unsafe export request."""


class SelectionError(CampaignError):
    """Raised when a requested filter cannot be applied."""


def _is_mapping(value: Any) -> bool:
    return isinstance(value, Mapping)


def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def _finite_nonnegative(value: Any) -> bool:
    return _is_number(value) and math.isfinite(float(value)) and float(value) >= 0


def _string(value: Any, allow_empty: bool = False) -> bool:
    return isinstance(value, str) and (allow_empty or bool(value.strip()))


def _id(value: Any, label: str) -> Optional[str]:
    if not isinstance(value, str) or not ID_PATTERN.fullmatch(value):
        return f'{label} must be a portable identifier (letter, then letters/numbers/hyphens)'  # type: ignore
    if value.upper() in RESERVED_NAMES:
        return f"{label} uses reserved Windows name {value!r}"
    if "/" in value or "\\" in value or ".." in value:
        return f"{label} contains path traversal"
    return None


def _unique_ids(items: Iterable[Mapping[str, Any]], field: str, domain: str, errors: List[str]) -> Dict[str, Mapping[str, Any]]:
    result: Dict[str, Mapping[str, Any]] = {}
    for index, item in enumerate(items):
        if not _is_mapping(item):
            errors.append(f"{domain}[{index}] must be an object")
            continue
        value = item.get(field)
        error = _id(value, f"{domain}[{index}].{field}")
        if error:
            errors.append(error)
            continue
        folded = value.casefold()
        if folded in result:
            errors.append(f"Duplicate {domain} ID (case-insensitive): {value}")
        else:
            result[folded] = item
    return result


def _parse_date(value: Any, label: str, errors: List[str]) -> Optional[_dt.date]:
    if not isinstance(value, str) or not DATE_PATTERN.fullmatch(value):
        errors.append(f"{label} must be an ISO date YYYY-MM-DD")
        return None
    try:
        return _dt.date.fromisoformat(value)
    except ValueError:
        errors.append(f"{label} is not a valid calendar date: {value}")
        return None


def _validate_language(value: Any, label: str, errors: List[str]) -> Optional[str]:
    if not isinstance(value, str) or not LANGUAGE_PATTERN.fullmatch(value):
        errors.append(f"{label} must be a BCP-47-like language tag")
        return None
    return value


def timezone_validation_notice(timezone: str) -> Optional[str]:
    """Return a disclosure when named timezone validation is unavailable."""
    if ZoneInfo is None:
        return f"Timezone validation unavailable for {timezone!r}; accepted as a named timezone without optional timezone data."
    try:
        ZoneInfo(timezone)
    except ZoneInfoNotFoundError:
        # A Windows Python build can have zoneinfo but no tzdata package.
        if sys.platform.startswith("win") and not available_timezones():
            return f"Timezone validation unavailable for {timezone!r} on this Windows runtime; accepted without optional timezone data."
        return None
    except ValueError:
        return None  # Invalid keys are reported by _validate_timezone below.
    return None


def _validate_timezone(value: Any, errors: List[str]) -> Optional[str]:
    if not _string(value):
        errors.append("campaign.timezone must be a named timezone")
        return None
    notice = timezone_validation_notice(value)
    if notice is None and ZoneInfo is not None:
        try:
            ZoneInfo(value)
        except (ZoneInfoNotFoundError, ValueError):
            errors.append(f"campaign.timezone is not a recognized named timezone: {value}")
    return value


def _validate_string_fields(obj: Mapping[str, Any], fields: Sequence[str], prefix: str, errors: List[str], allow_empty: bool = False) -> None:
    for field in fields:
        if field not in obj or not _string(obj.get(field), allow_empty=allow_empty):
            errors.append(f"{prefix}.{field} must be a {'string' if allow_empty else 'non-empty string'}")


def _validate_dependencies(value: Any, label: str, errors: List[str]) -> List[str]:
    if not isinstance(value, list):
        errors.append(f"{label} must be an array")
        return []
    result: List[str] = []
    seen: Set[str] = set()
    for index, dep in enumerate(value):
        error = _id(dep, f"{label}[{index}]")
        if error:
            errors.append(error)
            continue
        if dep.casefold() in seen:
            errors.append(f"Duplicate dependency in {label}: {dep}")
        seen.add(dep.casefold())
        result.append(dep)
    return result


def validate_campaign(campaign: Mapping[str, Any]) -> List[str]:
    """Return all validation errors without changing the authored object."""
    errors: List[str] = []
    if not _is_mapping(campaign):
        return ["campaign source must be a JSON object"]
    if campaign.get("schema_version") != SCHEMA_VERSION:
        errors.append(f"schema_version must be {SCHEMA_VERSION}")
    required_top = {"schema_version", "campaign", "references", "assets", "placements"}
    missing_top = sorted(required_top - set(campaign))
    errors.extend(f"Missing top-level field: {name}" for name in missing_top)
    authored = campaign.get("campaign")
    if not _is_mapping(authored):
        return errors + ["campaign must be an object"]

    campaign_fields = (
        "id", "title", "start_date", "end_date", "timezone", "languages", "brief",
        "direction", "objective", "audience", "offer", "cta", "destination", "kpi",
        "assumptions", "capacity",
    )
    _validate_string_fields(authored, ("id", "title", "brief", "direction", "objective", "audience"), "campaign", errors)
    _validate_string_fields(authored, ("offer", "cta", "destination"), "campaign", errors, allow_empty=True)
    id_error = _id(authored.get("id"), "campaign.id")
    if id_error:
        errors.append(id_error)
    start = _parse_date(authored.get("start_date"), "campaign.start_date", errors)
    end = _parse_date(authored.get("end_date"), "campaign.end_date", errors)
    if start and end and start > end:
        errors.append("campaign.start_date must not be after campaign.end_date")
    _validate_timezone(authored.get("timezone"), errors)

    languages = authored.get("languages")
    language_map: Dict[str, str] = {}
    if not isinstance(languages, list) or not languages:
        errors.append("campaign.languages must be a non-empty array")
    else:
        for index, language in enumerate(languages):
            checked = _validate_language(language, f"campaign.languages[{index}]", errors)
            if checked:
                key = checked.casefold()
                if key in language_map:
                    errors.append(f"Duplicate campaign language (case-insensitive): {checked}")
                language_map[key] = checked

    kpi = authored.get("kpi")
    if not _is_mapping(kpi):
        errors.append("campaign.kpi must be an object")
    else:
        _validate_string_fields(kpi, ("name", "definition", "source", "window"), "campaign.kpi", errors)
        for optional in ("baseline", "target"):
            if optional in kpi and not (_is_number(kpi[optional]) or _string(kpi[optional], allow_empty=True)):
                errors.append(f"campaign.kpi.{optional} must be numeric or an explicitly represented string")

    assumptions = authored.get("assumptions")
    if not isinstance(assumptions, list) or not all(_string(item) for item in assumptions):
        errors.append("campaign.assumptions must be an array of non-empty strings (empty when none are needed)")

    capacity = authored.get("capacity")
    session_map: Dict[str, Mapping[str, Any]] = {}
    session_dates: Dict[str, _dt.date] = {}
    if not _is_mapping(capacity):
        errors.append("campaign.capacity must be an object")
    else:
        for field in ("shoot_minutes", "design_minutes"):
            if not _finite_nonnegative(capacity.get(field)):
                errors.append(f"campaign.capacity.{field} must be finite and non-negative")
        sessions = capacity.get("sessions")
        if not isinstance(sessions, list):
            errors.append("campaign.capacity.sessions must be an array")
            sessions = []
        session_map = _unique_ids(sessions, "id", "capacity.sessions", errors)
        for index, session in enumerate(sessions):
            if not _is_mapping(session):
                continue
            label = f"campaign.capacity.sessions[{index}]"
            _validate_string_fields(session, ("location",), label, errors)
            if not _finite_nonnegative(session.get("minutes")) or float(session.get("minutes", -1)) <= 0:
                errors.append(f"{label}.minutes must be finite and greater than zero")
            session_date = _parse_date(session.get("date"), f"{label}.date", errors)
            if session_date:
                if start and session_date < start or end and session_date > end:
                    errors.append(f"{label}.date is outside the campaign window")
                key = str(session.get("id", "")).casefold()
                if key in session_dates:
                    errors.append(f"Duplicate session date: {session.get('date')}")
                session_dates[key] = session_date
            talent = session.get("talent")
            if not isinstance(talent, list) or not talent or not all(_string(person) for person in talent):
                errors.append(f"{label}.talent must be a non-empty array of strings")

    references = campaign.get("references")
    reference_map: Dict[str, str] = {}
    if not _is_mapping(references):
        errors.append("references must be an object mapping IDs to Markdown descriptions")
    else:
        for key, value in references.items():
            error = _id(key, "reference ID")
            if error:
                errors.append(error)
            if not _string(value, allow_empty=True):
                errors.append(f"reference {key!r} must map to a Markdown string")
            folded = key.casefold()
            if folded in reference_map:
                errors.append(f"Duplicate reference ID (case-insensitive): {key}")
            reference_map[folded] = key

    assets = campaign.get("assets")
    asset_map: Dict[str, Mapping[str, Any]] = {}
    if not isinstance(assets, list):
        errors.append("assets must be an array")
        assets = []
    asset_map = _unique_ids(assets, "id", "assets", errors)
    asset_uses: Dict[str, List[Mapping[str, Any]]] = defaultdict(list)
    asset_first_use: Dict[str, _dt.date] = {}
    for index, asset in enumerate(assets):
        if not _is_mapping(asset):
            continue
        label = f"assets[{index}]"
        kind = asset.get("type")
        if kind not in {"image", "video"}:
            errors.append(f"{label}.type must be image or video")
        _validate_string_fields(asset, ("title", "purpose", "format"), label, errors)
        for field in ("capture_minutes", "design_minutes"):
            if not _finite_nonnegative(asset.get(field)):
                errors.append(f"{label}.{field} must be finite and non-negative")
        session_id = asset.get("session_id")
        if session_id is not None:
            error = _id(session_id, f"{label}.session_id")
            if error:
                errors.append(error)
            elif session_id.casefold() not in session_map:
                errors.append(f"{label}.session_id dangles: {session_id}")
        _validate_dependencies(asset.get("dependencies"), f"{label}.dependencies", errors)
        shots = asset.get("shots")
        if not isinstance(shots, list) or not shots:
            errors.append(f"{label}.shots must be a non-empty array")
            shots = []
        if kind == "image" and len(shots) != 1:
            errors.append(f"{label} image assets must contain exactly one shot")
        elapsed = 0.0
        shot_ids: Set[str] = set()
        for shot_index, shot in enumerate(shots):
            shot_label = f"{label}.shots[{shot_index}]"
            if not _is_mapping(shot):
                errors.append(f"{shot_label} must be an object")
                continue
            shot_error = _id(shot.get("id"), f"{shot_label}.id")
            if shot_error:
                errors.append(shot_error)
            elif shot["id"].casefold() in shot_ids:
                errors.append(f"Duplicate shot ID in {label}: {shot['id']}")
            else:
                shot_ids.add(shot["id"].casefold())
            _validate_string_fields(shot, ("description", "prompt", "method"), shot_label, errors)
            refs = shot.get("refs")
            if not isinstance(refs, list) or not refs:
                errors.append(f"{shot_label}.refs must be a non-empty array")
            else:
                ref_seen: Set[str] = set()
                for ref in refs:
                    error = _id(ref, f"{shot_label}.refs item")
                    if error:
                        errors.append(error)
                    elif ref.casefold() not in reference_map:
                        errors.append(f"Dangling reference ID in {shot_label}: {ref}")
                    elif ref.casefold() in ref_seen:
                        errors.append(f"Duplicate reference in {shot_label}: {ref}")
                    ref_seen.add(ref.casefold())
            if kind == "video":
                seconds = shot.get("seconds")
                if not _is_number(seconds) or not math.isfinite(float(seconds)) or float(seconds) <= 0:
                    errors.append(f"{shot_label}.seconds must be finite and greater than zero")
                else:
                    elapsed += float(seconds)
        if kind == "video":
            if not _is_number(asset.get("seconds")) or not math.isfinite(float(asset.get("seconds"))) or float(asset.get("seconds")) <= 0:
                errors.append(f"{label}.seconds must be finite and greater than zero")
            elif abs(elapsed - float(asset["seconds"])) > 1e-6:
                errors.append(f"{label}.seconds contradicts its shot durations")
            if not _string(asset.get("edit"), allow_empty=True):
                errors.append(f"{label}.edit must be a Markdown string")
        elif "seconds" in asset or "edit" in asset:
            errors.append(f"{label} image assets must not declare video seconds/edit")
        if "reserve" in asset and not isinstance(asset["reserve"], bool):
            errors.append(f"{label}.reserve must be boolean")

    placements = campaign.get("placements")
    if not isinstance(placements, list):
        errors.append("placements must be an array")
        placements = []
    placement_map = _unique_ids(placements, "id", "placements", errors)
    for index, placement in enumerate(placements):
        if not _is_mapping(placement):
            continue
        label = f"placements[{index}]"
        _validate_string_fields(placement, ("channel", "title", "purpose", "audience", "message", "proof", "cta", "destination"), label, errors, allow_empty=True)
        date = _parse_date(placement.get("date"), f"{label}.date", errors)
        if date and ((start and date < start) or (end and date > end)):
            errors.append(f"{label}.date is outside the campaign window")
        fmt = placement.get("format")
        if fmt not in PLACEMENT_FORMATS:
            errors.append(f"{label}.format must be one of {sorted(PLACEMENT_FORMATS)}")
        status = placement.get("status")
        if status not in PLACEMENT_STATUSES:
            errors.append(f"{label}.status must be one of {sorted(PLACEMENT_STATUSES)}")
        placement_languages = placement.get("languages")
        normalized_placement_languages: Set[str] = set()
        if not isinstance(placement_languages, list) or not placement_languages:
            errors.append(f"{label}.languages must be a non-empty array")
        else:
            for language in placement_languages:
                checked = _validate_language(language, f"{label}.languages item", errors)
                if checked:
                    key = checked.casefold()
                    if key in normalized_placement_languages:
                        errors.append(f"Duplicate placement language: {checked}")
                    normalized_placement_languages.add(key)
                    if key not in language_map:
                        errors.append(f"Placement language is not declared by campaign: {checked}")
        copy = placement.get("copy", {})
        if not isinstance(copy, Mapping):
            errors.append(f"{label}.copy must be a language-to-text object")
        else:
            for language, text in copy.items():
                checked = _validate_language(language, f"{label}.copy language", errors)
                if checked and checked.casefold() not in normalized_placement_languages:
                    errors.append(f"{label}.copy language is not listed in placement.languages: {language}")
                if not _string(text, allow_empty=True):
                    errors.append(f"{label}.copy[{language!r}] must be a string")
        _validate_dependencies(placement.get("dependencies"), f"{label}.dependencies", errors)
        asset_ids = placement.get("asset_ids")
        if not isinstance(asset_ids, list) or not asset_ids:
            errors.append(f"{label}.asset_ids must be a non-empty array")
            asset_ids = []
        resolved_assets: List[Mapping[str, Any]] = []
        seen_asset_ids: Set[str] = set()
        for asset_id in asset_ids:
            error = _id(asset_id, f"{label}.asset_ids item")
            if error:
                errors.append(error)
                continue
            key = asset_id.casefold()
            if key in seen_asset_ids:
                errors.append(f"Duplicate asset in {label}: {asset_id}")
            seen_asset_ids.add(key)
            if key not in asset_map:
                errors.append(f"Dangling asset ID in {label}: {asset_id}")
            else:
                resolved_assets.append(asset_map[key])
                asset_uses[key].append(placement)
                if date and (key not in asset_first_use or date < asset_first_use[key]):
                    asset_first_use[key] = date
        if fmt == "image" and len(resolved_assets) != 1:
            errors.append(f"{label} image placement must reference exactly one asset")
        if fmt == "reel" and len(resolved_assets) != 1:
            errors.append(f"{label} Reel must reference exactly one asset")
        if fmt in {"image", "reel"} and resolved_assets and resolved_assets[0].get("type") != ("video" if fmt == "reel" else "image"):
            errors.append(f"{label} references an asset with the wrong type")
        if fmt in {"carousel", "story"} and resolved_assets and any(item.get("type") != "image" for item in resolved_assets):
            errors.append(f"{label} {fmt} must reference only image assets")

    for index, asset in enumerate(assets):
        if not _is_mapping(asset):
            continue
        key = str(asset.get("id", "")).casefold()
        if key not in asset_uses and not asset.get("reserve", False):
            errors.append(f"assets[{index}] has no placement use; mark reserve=true to report it as a reserve")
        session_id = asset.get("session_id")
        if session_id and key in asset_first_use and session_id.casefold() in session_dates and session_dates[session_id.casefold()] > asset_first_use[key]:
            errors.append(f"assets[{index}] capture session occurs after its first placement use")
    return errors


def validation_warnings(campaign: Mapping[str, Any]) -> List[str]:
    authored = campaign.get("campaign", {}) if _is_mapping(campaign) else {}
    timezone = authored.get("timezone") if _is_mapping(authored) else None
    if isinstance(timezone, str):
        notice = timezone_validation_notice(timezone)
        return [notice] if notice else []
    return []


def load_campaign(path: Path) -> Dict[str, Any]:
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        raise CampaignError(f"Unable to read campaign JSON {path}: {exc}") from exc
    errors = validate_campaign(data)
    if errors:
        raise CampaignError("Campaign validation failed:\n" + "\n".join(f"- {error}" for error in errors))
    return data


def _casefold_ids(values: Iterable[str]) -> Set[str]:
    return {value.casefold() for value in values}


def select_placements(campaign: Mapping[str, Any], ids: Optional[Sequence[str]] = None, format_name: Optional[str] = None, language: Optional[str] = None, status: Optional[str] = None) -> List[Mapping[str, Any]]:
    """Apply intersecting filters and return placements in date/ID order."""
    placements = list(campaign["placements"])
    known = {item["id"].casefold() for item in placements}
    requested: Optional[Set[str]] = None
    if ids is not None:
        requested = _casefold_ids(ids)
        unknown = sorted(requested - known)
        if unknown:
            raise SelectionError("Unknown placement ID(s): " + ", ".join(unknown))
    if format_name is not None and format_name not in PLACEMENT_FORMATS:
        raise SelectionError(f"Unknown placement format: {format_name}")
    if language is not None and not LANGUAGE_PATTERN.fullmatch(language):
        raise SelectionError(f"Invalid language filter: {language}")
    if status is not None and status not in PLACEMENT_STATUSES:
        raise SelectionError(f"Unknown placement status: {status}")
    result = []
    for placement in placements:
        if requested is not None and placement["id"].casefold() not in requested:
            continue
        if format_name is not None and placement["format"] != format_name:
            continue
        if language is not None and language.casefold() not in {item.casefold() for item in placement["languages"]}:
            continue
        if status is not None and placement["status"] != status:
            continue
        result.append(placement)
    return sorted(result, key=lambda item: (item["date"], item["id"].casefold()))


def _asset_index(campaign: Mapping[str, Any]) -> Dict[str, Mapping[str, Any]]:
    return {asset["id"].casefold(): asset for asset in campaign["assets"]}


def _selected_assets(campaign: Mapping[str, Any], placements: Sequence[Mapping[str, Any]]) -> List[Mapping[str, Any]]:
    selected = {asset_id.casefold() for placement in placements for asset_id in placement["asset_ids"]}
    return [asset for asset in campaign["assets"] if asset["id"].casefold() in selected]


def _production_export(campaign: Mapping[str, Any], assets: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    source_refs = campaign["references"]
    needed: Set[str] = set()
    for asset in assets:
        for shot in asset["shots"]:
            needed.update(ref.casefold() for ref in shot["refs"])
    references = {key: value for key, value in source_refs.items() if key.casefold() in needed}
    deliverables: List[Dict[str, Any]] = []
    for asset in assets:
        projected = {key: asset[key] for key in ("id", "type", "title", "purpose", "format", "shots")}
        if asset["type"] == "video":
            projected["seconds"] = asset["seconds"]
            projected["edit"] = asset["edit"]
        deliverables.append(projected)
    return {
        "brief": campaign["campaign"]["brief"],
        "direction": campaign["campaign"]["direction"],
        "references": references,
        "deliverables": deliverables,
        "counts": {
            "image": sum(asset["type"] == "image" for asset in assets),
            "video": sum(asset["type"] == "video" for asset in assets),
        },
        "handoff": (
            "Selected authored assets only. Review references, rights, copy, localization, "
            "measurement and approval before any provider generation or publication. "
            "No rendered previews are claimed by this planner."
        ),
    }


def _copy_gaps(placement: Mapping[str, Any]) -> List[str]:
    copy = placement.get("copy", {})
    return [language for language in placement["languages"] if language.casefold() not in {key.casefold() for key in copy}]


def _workload(campaign: Mapping[str, Any], placements: Sequence[Mapping[str, Any]], assets: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    by_format = Counter(placement["format"] for placement in placements)
    still_uses = sum(len(placement["asset_ids"]) for placement in placements if placement["format"] in STILL_FORMATS)
    video_uses = sum(placement["format"] == "reel" for placement in placements)
    localized_stills = sum(len(placement["asset_ids"]) * len(placement["languages"]) for placement in placements if placement["format"] in STILL_FORMATS)
    capture_by_session: Dict[str, float] = defaultdict(float)
    unallocated_capture = 0.0
    for asset in assets:
        if asset.get("session_id"):
            capture_by_session[asset["session_id"]] += float(asset["capture_minutes"])
        else:
            unallocated_capture += float(asset["capture_minutes"])
    capacity = campaign["campaign"]["capacity"]
    session_by_id = {session["id"]: session for session in capacity["sessions"]}
    session_rows: List[Dict[str, Any]] = []
    capacity_warnings: List[str] = []
    for session in capacity["sessions"]:
        used = capture_by_session.get(session["id"], 0.0)
        available = float(session["minutes"])
        row = {"id": session["id"], "date": session["date"], "location": session["location"], "estimated_capture_minutes": used, "session_minutes": available, "remaining_minutes": available - used}
        session_rows.append(row)
        if used > available:
            capacity_warnings.append(f"Session {session['id']} is over estimated capacity by {used - available:g} minutes.")
    if unallocated_capture:
        capacity_warnings.append(f"{unallocated_capture:g} estimated capture minutes have no session allocation.")
    total_capture = sum(float(asset["capture_minutes"]) for asset in assets)
    total_design = sum(float(asset["design_minutes"]) for asset in assets)
    if total_capture > float(capacity["shoot_minutes"]):
        capacity_warnings.append(f"Estimated capture exceeds campaign shoot capacity by {total_capture - float(capacity['shoot_minutes']):g} minutes.")
    if total_design > float(capacity["design_minutes"]):
        capacity_warnings.append(f"Estimated design exceeds campaign design capacity by {total_design - float(capacity['design_minutes']):g} minutes.")
    missing_localization = [{"placement_id": placement["id"], "languages": _copy_gaps(placement)} for placement in placements if _copy_gaps(placement)]
    return {
        "selected_placement_count": len(placements),
        "placements_by_format": {fmt: by_format.get(fmt, 0) for fmt in sorted(PLACEMENT_FORMATS)},
        "still_image_uses": still_uses,
        "finished_video_uses": video_uses,
        "unique_image_assets": sum(asset["type"] == "image" for asset in assets),
        "unique_video_assets": sum(asset["type"] == "video" for asset in assets),
        "localized_still_artboard_uses": localized_stills,
        "capture_minutes": total_capture,
        "design_minutes": total_design,
        "session_allocation": session_rows,
        "capacity": {"shoot_minutes": capacity["shoot_minutes"], "design_minutes": capacity["design_minutes"]},
        "capacity_warnings": capacity_warnings,
        "feasibility": "estimated_only; warnings do not establish feasibility" if capacity_warnings else "estimated_only; no modeled capacity warning",
        "missing_localization": missing_localization,
    }


def _impact(campaign: Mapping[str, Any], placements: Sequence[Mapping[str, Any]], changed_dependency: str) -> Dict[str, Any]:
    asset_map = _asset_index(campaign)
    affected: List[Mapping[str, Any]] = []
    affected_assets: Set[str] = set()
    direct_ids: List[str] = []
    for placement in placements:
        direct = changed_dependency.casefold() in _casefold_ids(placement["dependencies"])
        via_asset = False
        for asset_id in placement["asset_ids"]:
            asset = asset_map[asset_id.casefold()]
            if changed_dependency.casefold() in _casefold_ids(asset.get("dependencies", [])):
                via_asset = True
                affected_assets.add(asset["id"])
        if direct or via_asset:
            affected.append(placement)
            if direct:
                direct_ids.append(placement["id"])
    languages = sorted({language for placement in affected for language in placement["languages"]}, key=str.casefold)
    return {
        "changed_dependency": changed_dependency,
        "affected_placement_ids": [placement["id"] for placement in affected],
        "direct_placement_ids": direct_ids,
        "affected_asset_ids": sorted(affected_assets, key=str.casefold),
        "affected_language_variants": [{"placement_id": placement["id"], "languages": placement["languages"]} for placement in affected],
        "affected_languages": languages,
        "approvals_needing_re_review": [placement["id"] for placement in affected if placement["status"] == "approved"],
        "approval_mutations": [],
        "note": "Impact is advisory only; authored copy, dates, statuses and approvals were not mutated.",
    }


def _brief_markdown(campaign: Mapping[str, Any]) -> str:
    data = campaign["campaign"]
    refs = campaign["references"]
    brand_keys = [key for key in refs if key.casefold() in {"brand-dna", "brand_dna", "branddna"}]
    brand_note = "\n".join(f"- Approved Brand DNA reference: `{key}` — {refs[key]}" for key in brand_keys) or "- Approved Brand DNA reference: not supplied."
    assumptions = "\n".join(f"- {item}" for item in data["assumptions"])
    return f"""# {data['title']}\n\n## Objective and audience\n\n- **Objective:** {data['objective']}\n- **Audience:** {data['audience']}\n- **Offer:** {data['offer'] or '[Explicitly not supplied]'}\n- **CTA:** {data['cta'] or '[Explicitly not supplied]'}\n- **Destination:** {data['destination'] or '[Explicitly not supplied]'}\n\n## Claim and evidence notes\n\n{data['brief']}\n\nEvidence is authored in the campaign source only; this export does not verify claims, prices, availability, rights, or measurement.\n\n## KPI\n\n- **Name:** {data['kpi']['name']}\n- **Definition:** {data['kpi']['definition']}\n- **Source:** {data['kpi']['source']}\n- **Window:** {data['kpi']['window']}\n\n## Direction\n\n{data['direction']}\n\n## Assumptions\n\n{assumptions}\n\n## Brand DNA\n\n{brand_note}\n"""


def _calendar_csv(placements: Sequence[Mapping[str, Any]]) -> str:
    rows: List[List[Any]] = []
    for placement in placements:
        rows.append([
            placement["date"], placement["id"], placement["channel"], placement["format"],
            placement["title"], ";".join(placement["languages"]), placement["status"],
        ])
    from io import StringIO
    output = StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["date", "id", "channel", "format", "title", "languages", "approval_state"])
    writer.writerows(rows)
    return output.getvalue()


def _placement_briefs(placements: Sequence[Mapping[str, Any]]) -> str:
    chunks = ["# Placement briefs", "", "Selected authored placements are written in date/ID order. Empty proof, CTA or destination fields would remain explicit rather than being approved silently.", ""]
    for placement in placements:
        gaps = _copy_gaps(placement)
        chunks.extend([
            f"## {placement['id']} — {placement['title']}",
            "",
            f"- **Date / channel / format:** {placement['date']} · {placement['channel']} · {placement['format']}",
            f"- **Purpose:** {placement['purpose']}",
            f"- **Audience:** {placement['audience']}",
            f"- **Message:** {placement['message'] or '[Explicitly not supplied]'}",
            f"- **Proof:** {placement['proof'] or '[Explicitly not supplied]'}",
            f"- **CTA / destination:** {placement['cta'] or '[Explicitly not supplied]'} / {placement['destination'] or '[Explicitly not supplied]'}",
            f"- **Assets:** {', '.join(placement['asset_ids'])}",
            f"- **Dependencies:** {', '.join(placement['dependencies']) or '[none declared]'}",
            f"- **Languages:** {', '.join(placement['languages'])}",
            f"- **Copy/localization gaps:** {', '.join(gaps) if gaps else 'none reported'}",
            f"- **Status:** {placement['status']}",
            "",
        ])
    return "\n".join(chunks)


def _workload_markdown(workload: Mapping[str, Any]) -> str:
    warnings = "\n".join(f"- {warning}" for warning in workload["capacity_warnings"]) or "- None modeled for this selection."
    sessions = "\n".join(f"- `{row['id']}`: {row['estimated_capture_minutes']:g}/{row['session_minutes']:g} minutes estimated" for row in workload["session_allocation"]) or "- No selected capture sessions."
    return f"""# Workload\n\nThis is an authored estimate, not a feasibility guarantee.\n\n- Selected placements: {workload['selected_placement_count']}\n- Placements by format: {workload['placements_by_format']}\n- Still-image uses: {workload['still_image_uses']}\n- Finished-video uses: {workload['finished_video_uses']}\n- Unique image assets: {workload['unique_image_assets']}\n- Unique video assets: {workload['unique_video_assets']}\n- Localized still-artboard uses: {workload['localized_still_artboard_uses']}\n- Deduplicated capture estimate: {workload['capture_minutes']:g} minutes\n- Deduplicated design estimate: {workload['design_minutes']:g} minutes\n- Feasibility label: {workload['feasibility']}\n\n## Session allocation\n\n{sessions}\n\n## Capacity warnings\n\n{warnings}\n\n## Localization\n\nMissing localization is reported in `03-workload.json`; this helper does not translate or claim final localized artwork.\n"""


def _handoff(campaign: Mapping[str, Any], placements: Sequence[Mapping[str, Any]], assets: Sequence[Mapping[str, Any]], workload: Mapping[str, Any]) -> str:
    return f"""# Campaign handoff\n\n- Selected placements: {len(placements)}\n- Selected unique production assets: {len(assets)}\n- Actual planning output paths: `campaign.json`, `00-campaign-brief.md`, `01-calendar.csv`, `02-placement-briefs.md`, `03-workload.json`, `03-workload.md`, `exports/production.json`, and `exports/handoff.md`.\n- Assumptions: preserve the authored assumptions in `campaign.json`; costs are estimated minutes, never provider prices.\n- Production steps: review the written briefs; confirm source assets, rights, copy, localization, approvals and measurement; then pass `exports/production.json` to the unchanged standalone renderer using a new output directory.\n- Missing localization: see `03-workload.json` and the placement briefs; no translation or localized artwork is claimed.\n- Approval/rights/measurement limits: statuses are authored planning states, rights are not verified, and KPI sources are not queried.\n- Pending follow-ups: resolve all copy/evidence/destination gaps, verify offer and price, confirm capacity and capture availability, and record approval before generation or publication.\n- Render claim: no images or videos were generated, and this written preview is not a rendered preview.\n"""


def _write_text(root: Path, relative: str, content: str) -> None:
    destination = root / relative
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(content.rstrip() + "\n", encoding="utf-8", newline="\n")


def _write_json(root: Path, relative: str, value: Any) -> None:
    _write_text(root, relative, json.dumps(value, ensure_ascii=False, indent=2, sort_keys=False))


def export_campaign(campaign: Mapping[str, Any], destination: Path, placements: Sequence[Mapping[str, Any]], changed_dependency: Optional[str] = None) -> None:
    """Write a selected campaign to a new directory via a sibling staging directory."""
    destination = destination.resolve()
    if destination.exists():
        raise CampaignError("Choose a new campaign output directory; existing directories are never overwritten.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    assets = _selected_assets(campaign, placements)
    workload = _workload(campaign, placements, assets)
    production = _production_export(campaign, assets)
    staging = Path(tempfile.mkdtemp(prefix=f".{destination.name}.", dir=str(destination.parent)))
    try:
        _write_json(staging, "campaign.json", campaign)
        _write_text(staging, "00-campaign-brief.md", _brief_markdown(campaign))
        _write_text(staging, "01-calendar.csv", _calendar_csv(placements))
        _write_text(staging, "02-placement-briefs.md", _placement_briefs(placements))
        _write_json(staging, "03-workload.json", workload)
        _write_text(staging, "03-workload.md", _workload_markdown(workload))
        if changed_dependency is not None:
            impact = _impact(campaign, placements, changed_dependency)
            _write_json(staging, "04-impact.json", impact)
            _write_text(staging, "04-impact.md", "# Dependency impact\n\n" + json.dumps(impact, ensure_ascii=False, indent=2))
        _write_json(staging, "exports/production.json", production)
        _write_text(staging, "exports/handoff.md", _handoff(campaign, placements, assets, workload))
        staging.rename(destination)
    finally:
        if staging.exists():
            shutil.rmtree(staging)


def plan_campaign(source: Path, destination: Path, ids: Optional[Sequence[str]] = None, format_name: Optional[str] = None, language: Optional[str] = None, status: Optional[str] = None, changed_dependency: Optional[str] = None) -> Tuple[int, List[str]]:
    campaign = load_campaign(source)
    if changed_dependency is not None:
        error = _id(changed_dependency, "changed dependency")
        if error:
            raise SelectionError(error)
    placements = select_placements(campaign, ids=ids, format_name=format_name, language=language, status=status)
    warnings = validation_warnings(campaign)
    if not placements:
        return 0, warnings
    export_campaign(campaign, destination, placements, changed_dependency=changed_dependency)
    return len(placements), warnings


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("campaign_json", type=Path, help="authored campaign JSON")
    parser.add_argument("output_dir", type=Path, help="new output directory; never overwritten")
    parser.add_argument("--ids", help="comma-separated placement IDs")
    parser.add_argument("--format", dest="format_name", choices=sorted(PLACEMENT_FORMATS))
    parser.add_argument("--language")
    parser.add_argument("--status", choices=sorted(PLACEMENT_STATUSES))
    parser.add_argument("--changed-dependency", dest="changed_dependency")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    ids = None
    if args.ids is not None:
        ids = [item.strip() for item in args.ids.split(",") if item.strip()]
        if not ids:
            parser.error("--ids requires at least one placement ID")
    try:
        count, warnings = plan_campaign(args.campaign_json, args.output_dir, ids=ids, format_name=args.format_name, language=args.language, status=args.status, changed_dependency=args.changed_dependency)
    except (CampaignError, OSError) as exc:
        parser.error(str(exc))
    for warning in warnings:
        print(f"Warning: {warning}", file=sys.stderr)
    if count == 0:
        print("Matched placements: 0; no files written.")
    else:
        print(f"Matched placements: {count}; wrote {args.output_dir.resolve()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
