"""MataFound Sprint 3 bridge: browser interface -> existing Python matcher.

Run from the ROOT of the Matafound repository:
    python3 -m uvicorn api_server:app --host 127.0.0.1 --port 8000
Then open http://127.0.0.1:8000/ (do not open index.html as a file).

This imports, rather than reimplements, the team's existing src modules.
The browser sends its local reports with each request. No shared database or login
is provided by this Sprint 3 integration.
"""

from __future__ import annotations

from datetime import date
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
FRONTEND = ROOT / 'frontend'
app = FastAPI(title='MataFound matching API')


class MatchingRequest(BaseModel):
    selected_id: str | int
    reports: list[dict[str, Any]] = Field(default_factory=list, max_length=2000)


def to_record(data: dict[str, Any]) -> Records:
    """Convert the frontend's JSON into the existing backend's Records schema."""
    r = Records()
    try:
        r.category = str(data['category']).strip()
        locations = data.get('locations', [])
        if isinstance(locations, str):
            locations = locations.split('|')
        if not isinstance(locations, list):
            raise ValueError('locations must be a list')
        locations = [str(loc).strip() for loc in locations if str(loc).strip()]
        if not locations:
            raise ValueError('location is required')
        r.location = '|'.join(locations[:2])
        r.color = str(data.get('color') or '').strip()
        raw_date = str(data['date']).replace('-', '')
        if len(raw_date) != 8 or not raw_date.isdigit():
            raise ValueError('date must be YYYY-MM-DD or YYYYMMDD')
        r.date = int(raw_date)
        # Reuse backend date validation (YYYYMMDD, including invalid calendar dates).
        ReadFilter().parseDate(r.date)
        r.description = str(data.get('description') or '').strip()
        r.UF = str(data.get('privateFeatures') or data.get('UF') or '').strip()
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        raise ValueError(f'Invalid report: {exc}') from exc
    return r


def jsonify_record(item: Records) -> dict[str, Any]:
    return {
        'category': item.category,
        'color': item.color,
        'locations': item.location.split('|'),
        'date': f'{item.date:08d}'[:4] + '-' + f'{item.date:08d}'[4:6] + '-' + f'{item.date:08d}'[6:],
        'description': item.description,
        'total': round(float(item.totalScore), 2),
        'loc': round(float(item.locationScore), 2),
        'colorScore': round(float(item.colorScore), 2),
        'dateScore': round(float(item.dateScore), 2),
        'desc': round(float(item.descriptionScore), 2),
        'uf': round(float(item.ufScore), 2),
    }


@app.post('/api/matches')
def matches(request: MatchingRequest):
    selected = next((r for r in request.reports if str(r.get('id')) == str(request.selected_id)), None)
    if selected is None:
        raise HTTPException(status_code=404, detail='Selected report was not found')
    if selected.get('type') not in ('lost', 'found'):
        raise HTTPException(status_code=400, detail='Report type must be lost or found')

    try:
        selected_rec = to_record(selected)
        opposite = []
        objects = {}
        for raw in request.reports:
            if str(raw.get('id')) == str(request.selected_id) or raw.get('type') == selected['type']:
                continue
            rec = to_record(raw)
            opposite.append(rec)
            objects[id(rec)] = str(raw.get('id'))
        if selected['type'] == 'lost':
            filtered = ReadFilter().filter(selected_rec, opposite)
            scored = Scoring().Scorer(filtered, selected_rec)
            ranked = Ranking.rankMatches(scored)
        else:
            # The existing backend filters lost -> found. For a selected found item,
            # calculate matching for each lost report and rank by the same scoring rules.
            scored = []
            for lost in opposite:
                if ReadFilter().filter(lost, [selected_rec]):
                    # Scorer mutates its second argument (the found record). Make a fresh
                    # copy so each lost comparison has its own score values.
                    found_copy = to_record(selected)
                    Scoring().Scorer([found_copy], lost)
                    scored.append((lost, found_copy))
            # Use the backend Ranking logic, selecting found score for each lost item.
            for lost, score_record in scored:
                lost.locationScore = score_record.locationScore
                lost.colorScore = score_record.colorScore
                lost.dateScore = score_record.dateScore
                lost.descriptionScore = score_record.descriptionScore
                lost.ufScore = score_record.ufScore
                lost.totalScore = score_record.totalScore
            ranked = Ranking.rankMatches([lost for lost, _ in scored])
        result = []
        for rec in ranked:
            item = jsonify_record(rec)
            item['id'] = objects[id(rec)]
            result.append(item)
        return {'matches': result, 'algorithm': 'Python ReadFilter + Scoring + Ranking + spaCy'}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@app.get('/api/health')
def health():
    return {'status': 'ok', 'backend': 'MataFound Python'}


@app.get('/')
def index():
    return FileResponse(FRONTEND / 'index.html')


app.mount('/', StaticFiles(directory=FRONTEND), name='frontend')
