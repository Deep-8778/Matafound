# Frontend and Python integration

MataFound's web interface uses JavaScript for its pages and form interactions. Matching is handled by the Python code in `src/` through a small FastAPI server.

## Request flow

1. A student fills out a lost or found report and clicks Submit.
2. JavaScript sends it to `POST /api/reports`; Python validates the fields and saves the report into a six-column CSV file under `src/data/`.
3. The Matches page calls `POST /api/matches`. The API reads saved CSV reports and combines them with reports currently in the browser, removing duplicates.
4. The API converts the records into the existing `Records` objects and calls `ReadFilter`, `Scoring`, and `Ranking`. Description and unique-feature scoring use `text_similarity.py`, which loads spaCy's `en_core_web_md` model.
5. Python returns up to three qualifying matches. The same JavaScript UI displays the scores and item details.

Importing a CSV from the web interface also sends its valid rows to Python for saving, rather than keeping the import only in the browser.

The API reuses the existing Python matching classes; it does not create another scoring algorithm.

## API endpoints

| Endpoint | Method | Purpose |
| --- | --- | --- |
| `/` | GET | Open the web interface |
| `/api/health` | GET | Check whether the server is responding |
| `/api/reports` | POST | Validate and save a submitted report to CSV |
| `/api/reports/import` | POST | Save imported lost or found reports to CSV |
| `/api/reports/remove` | POST | Remove a report from its saved CSV |
| `/api/reports/counts` | GET | See how many reports are saved in each CSV |
| `/api/matches` | POST | Read saved CSV records and run Python matching for a selected report |

A request to `/api/matches` contains `selected_id` and `reports`. Each report includes its type (`lost` or `found`), category, color, location(s), date, description, and optional unique features. The response contains up to three matches, their overall scores, and the individual scoring components.

## Running and testing

See the main `README.md` for installation and commands. Once the server is running at `http://127.0.0.1:8000`, import the two CSV files in `frontend/data/`, select a lost report, and check the matching results. Then submit another lost report through the form. The server saves it in `src/data/submitted_lost_reports.csv` before the UI shows a success message. Open `/api/reports/counts` to confirm it was saved.

For example, matching a black backpack lost at University Library against an identical found report should give a high score. A found report dated before the lost report is excluded by the Python date filter. A report with no eligible found items should show no matches.

## Data and limitations

- New and imported reports are saved in `src/data/submitted_lost_reports.csv` and `src/data/submitted_found_reports.csv`, on the computer running the API. These are not a hosted database.
- Each browser also stores a list of reports in `localStorage` to populate the report picker. Reports already saved in the browser before this update are not automatically backfilled into the new CSV files.
- The CSV import controls add reports to both the server's CSV files and the current browser. The original datasets in `src/data/` are left untouched.
- Generated CSV files may contain private item information and should not be committed to GitHub.
- Python and spaCy calculate matching scores. JavaScript handles display and sends requests; it does not substitute its own text similarity score.
- Authentication, role-based permissions, protected found-report details, and ownership verification are not implemented yet.
- This server is set up for local development and class demonstration, not public deployment.

If you change the frontend files, reload the browser. If the server cannot find `en_core_web_md`, activate your virtual environment, run `python -m spacy download en_core_web_md`, and restart the server.
