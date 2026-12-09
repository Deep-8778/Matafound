# Frontend and Python integration

MataFound's web interface uses JavaScript for its pages and form interactions. Matching is handled by the Python code in `src/` through a small FastAPI server.

## Request flow

1. A student submits a report or selects an existing report on the Matches page.
2. The browser sends the selected report ID and its locally saved reports to `POST /api/matches` as JSON.
3. `api_server.py` converts the report fields into `Records` objects, including dates in `YYYYMMDD` format and one or two location names.
4. The existing `ReadFilter`, `Scoring`, and `Ranking` classes filter, score, and rank possible matches. Description and unique-feature scoring use `text_similarity.py`, which loads spaCy's `en_core_web_md` model.
5. The API returns the highest-ranked qualifying results, and `frontend/app.js` displays them on the Matches page.

The API reuses the existing Python matching classes; it does not create another scoring algorithm.

## API endpoints

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Open the web interface |
| `/api/health` | GET | Check whether the server is responding |
| `/api/matches` | POST | Run Python matching for a selected report |

A request to `/api/matches` contains `selected_id` and `reports`. Each report includes its type (`lost` or `found`), category, color, location(s), date, description, and optional unique features. The response contains up to three matches, their overall scores, and the individual scoring components.

## Running and testing

See the main `README.md` for installation and commands. Once the server is running at `http://127.0.0.1:8000`, test the integration by importing the two CSV files in `frontend/data/` and selecting a lost-item report.

For example, matching a black backpack lost at University Library against an identical found report should give a high score. A found report dated before the lost report is excluded by the Python date filter. A report with no eligible found items should show no matches.

## Data and limitations

- Reports entered or imported in the browser are kept in `localStorage`, not in a shared database. Each browser has its own saved reports.
- The CSV import controls load reports into that browser. The existing CSV files under `src/data/` remain available for the command-line program and for importing manually.
- Python and spaCy calculate matching scores. JavaScript handles display and sends requests; it does not substitute its own text similarity score.
- Authentication, role-based permissions, protected found-report details, and ownership verification are not implemented yet.
- This server is set up for local development and class demonstration, not public deployment.

If you change the frontend files, reload the browser. If the server cannot find `en_core_web_md`, activate your virtual environment, run `python -m spacy download en_core_web_md`, and restart the server.
