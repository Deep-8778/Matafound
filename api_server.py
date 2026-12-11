"""MataFound web API: save reports as CSV and run the existing Python matcher.

Start from the repository root:
    python -m uvicorn api_server:app --host 127.0.0.1 --port 8000
"""

from __future__ import annotations

import csv
import hashlib
import os
import tempfile
import threading
from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from src.ReadFilter import ReadFilter
from src.Records import Records
from src.Scoring import Scoring
from src.Ranking import Ranking

ROOT = Path(__file__).resolve().parent
FRONTEND = ROOT / "frontend"
DATA_DIR = ROOT / "src" / "data"
CSV_COLUMNS = ["category", "location", "color", "date", "description", "UF"]
REPORT_FILES = {
    "lost": DATA_DIR / "submitted_lost_reports.csv",
    "found": DATA_DIR / "submitted_found_reports.csv",
}
_csv_lock = threading.Lock()

app = FastAPI(title="MataFound matching API")


class MatchingRequest(BaseModel):
    selected_id: str | int
    reports: list[dict[str, Any]] = Field(default_factory=list, max_length=2000)


class ReportRequest(BaseModel):
    report: dict[str, Any]


class ReportImportRequest(BaseModel):
    reports: list[dict[str, Any]] = Field(min_length=1, max_length=2000)


def to_record(data: dict[str, Any]) -> Records:
    """Convert a web report into the record used by the Python algorithm."""
    record = Records()
    try:
        record.category = str(data["category"]).strip()
        locations = data.get("locations", data.get("location", []))
        if isinstance(locations, str):
            locations = locations.split("|")
        if not isinstance(locations, list):
            raise ValueError("locations must be a list")
        locations = [str(loc).strip() for loc in locations if str(loc).strip()]
        report_type = data.get("type")
        if report_type not in ("lost", "found"):
            raise ValueError("report type must be lost or found")
        if not locations or len(locations) > (2 if report_type == "lost" else 1):
            raise ValueError("invalid number of locations")
        record.location = "|".join(locations)
        record.color = str(data.get("color") or "").strip()
        date_str = str(data["date"]).replace("-", "")
        if len(date_str) != 8 or not date_str.isdigit():
            raise ValueError("date must be YYYY-MM-DD or YYYYMMDD")
        record.date = int(date_str)
        ReadFilter().parseDate(record.date)
        record.description = str(data.get("description") or "").strip()
        record.UF = str(data.get("privateFeatures") or data.get("UF") or "").strip()
        if not record.category:
            raise ValueError("category is required")
    except (KeyError, ValueError, TypeError, OverflowError) as exc:
        raise ValueError(f"Invalid report: {exc}") from exc
    return record


def csv_values(record: Records) -> list[str]:
    return [
        record.category, record.location, record.color, str(record.date),
        record.description, record.UF,
    ]


def report_key(record: Records, report_type: str) -> tuple[str, ...]:
    return (report_type,) + tuple(value.strip().lower() for value in csv_values(record))


def read_saved_reports(report_type: str) -> list[dict[str, Any]]:
    """Load previously saved six-column reports (including quoted CSV values)."""
    path = REPORT_FILES[report_type]
    if not path.exists():
        return []
    results = []
    with path.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            try:
                raw = {
                    "type": report_type,
                    "category": row["category"],
                    "locations": row["location"].split("|"),
                    "color": row["color"],
                    "date": row["date"],
                    "description": row["description"],
                    "privateFeatures": row.get("UF", ""),
                }
                rec = to_record(raw)
                digest = hashlib.sha256("\0".join(report_key(rec, report_type)).encode()).hexdigest()[:16]
                raw["id"] = f"csv_{digest}"
                results.append(raw)
            except (KeyError, TypeError, ValueError):
                # Skip invalid rows rather than preventing the remaining reports from matching.
                continue
    return results


def save_reports(reports: list[dict[str, Any]]) -> dict[str, int]:
    """Append new reports to CSV, without duplicating existing records."""
    prepared: dict[str, list[Records]] = {"lost": [], "found": []}
    for raw in reports:
        rec = to_record(raw)
        prepared[raw["type"]].append(rec)

    added = {"lost": 0, "found": 0}
    with _csv_lock:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        for report_type, records in prepared.items():
            if not records:
                continue
            path = REPORT_FILES[report_type]
            existing_keys = {
                report_key(to_record(row), report_type)
                for row in read_saved_reports(report_type)
            }
            new_records = []
            for rec in records:
                key = report_key(rec, report_type)
                if key not in existing_keys:
                    existing_keys.add(key)
                    new_records.append(rec)
            if not new_records:
                continue
            write_header = not path.exists() or path.stat().st_size == 0
            with path.open("a", encoding="utf-8", newline="") as handle:
                writer = csv.writer(handle)
                if write_header:
                    writer.writerow(CSV_COLUMNS)
                writer.writerows(csv_values(rec) for rec in new_records)
            added[report_type] = len(new_records)
    return added


def jsonify_record(item: Records) -> dict[str, Any]:
    date_text = f"{item.date:08d}"
    return {
        "category": item.category,
        "color": item.color,
        "locations": item.location.split("|"),
        "date": f"{date_text[:4]}-{date_text[4:6]}-{date_text[6:]}",
        "description": item.description,
        "total": round(float(item.totalScore), 2),
        "loc": round(float(item.locationScore), 2),
        "colorScore": round(float(item.colorScore), 2),
        "dateScore": round(float(item.dateScore), 2),
        "desc": round(float(item.descriptionScore), 2),
        "uf": round(float(item.ufScore), 2),
    }


@app.post("/api/reports")
def submit_report(request: ReportRequest):
    try:
        saved = save_reports([request.report])
        return {"status": "saved", "added": saved}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="Could not save report CSV") from exc


@app.post("/api/reports/import")
def import_reports(request: ReportImportRequest):
    try:
        saved = save_reports(request.reports)
        return {"status": "saved", "added": saved}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="Could not save imported reports") from exc


@app.post("/api/reports/remove")
def remove_report(request: ReportRequest):
    """Remove a locally saved report from its CSV when removed in the UI."""
    try:
        raw = request.report
        rec = to_record(raw)
        report_type = raw["type"]
        key = report_key(rec, report_type)
        path = REPORT_FILES[report_type]
        with _csv_lock:
            saved_rows = read_saved_reports(report_type)
            remaining = [
                r for r in saved_rows
                if report_key(to_record(r), report_type) != key
            ]
            removed_count = len(saved_rows) - len(remaining)
            if removed_count:
                # Atomic replacement prevents incomplete CSV files after an error.
                tmp_path = None
                try:
                    with tempfile.NamedTemporaryFile(
                        mode="w", encoding="utf-8", newline="",
                        dir=path.parent, prefix=".reports-", suffix=".tmp", delete=False,
                    ) as handle:
                        tmp_path = Path(handle.name)
                        writer = csv.writer(handle)
                        writer.writerow(CSV_COLUMNS)
                        for row in remaining:
                            writer.writerow(csv_values(to_record(row)))
                    os.replace(tmp_path, path)
                finally:
                    if tmp_path is not None and tmp_path.exists():
                        tmp_path.unlink()
        return {"status": "ok", "removed": removed_count}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="Could not update report CSV") from exc


@app.get("/api/reports/counts")
def report_counts():
    """Convenient check that the CSV persistence step worked."""
    with _csv_lock:
        return {
            "lost": len(read_saved_reports("lost")),
            "found": len(read_saved_reports("found")),
        }


@app.post("/api/matches")
def matches(request: MatchingRequest):
    selected = next((r for r in request.reports if str(r.get("id")) == str(request.selected_id)), None)
    if selected is None:
        raise HTTPException(status_code=404, detail="Selected report was not found")
    if selected.get("type") not in ("lost", "found"):
        raise HTTPException(status_code=400, detail="Report type must be lost or found")

    try:
        selected_rec = to_record(selected)
        opposite_type = "found" if selected["type"] == "lost" else "lost"
        # Browser reports include any older unsaved examples; the CSV reports are
        # loaded independently so new submissions remain available after reloads.
        candidates = [
            r for r in request.reports
            if str(r.get("id")) != str(request.selected_id)
            and r.get("type") == opposite_type
        ]
        candidates.extend(read_saved_reports(opposite_type))

        seen = set()
        opposite: list[Records] = []
        ids: dict[int, str] = {}
        for raw in candidates:
            rec = to_record(raw)
            key = report_key(rec, opposite_type)
            if key in seen:
                continue
            seen.add(key)
            opposite.append(rec)
            ids[id(rec)] = str(raw.get("id", ""))

        if selected["type"] == "lost":
            filtered = ReadFilter().filter(selected_rec, opposite)
            ranked = Ranking.rankMatches(Scoring().Scorer(filtered, selected_rec))
        else:
            scored: list[Records] = []
            for lost in opposite:
                if ReadFilter().filter(lost, [selected_rec]):
                    comparison = to_record(selected)
                    Scoring().Scorer([comparison], lost)
                    for field in (
                        "locationScore", "colorScore", "dateScore",
                        "descriptionScore", "ufScore", "totalScore",
                    ):
                        setattr(lost, field, getattr(comparison, field))
                    scored.append(lost)
            ranked = Ranking.rankMatches(scored)

        result = []
        for rec in ranked:
            entry = jsonify_record(rec)
            entry["id"] = ids[id(rec)]
            result.append(entry)
        return {"matches": result, "algorithm": "Python ReadFilter + Scoring + Ranking + spaCy"}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except OSError as exc:
        raise HTTPException(status_code=500, detail="Could not read report CSV") from exc


@app.get("/api/health")
def health():
    return {"status": "ok", "backend": "MataFound Python"}


@app.get("/")
def index():
    return FileResponse(FRONTEND / "index.html")


app.mount("/", StaticFiles(directory=FRONTEND), name="frontend")
