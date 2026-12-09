# MataFound: Sprint 3 UI connected to existing Python matching backend

This package keeps the existing CSUN UI design. It adds an HTTP API that **imports your team's existing** `src.ReadFilter`, `src.Scoring`, `src.Ranking`, and `src.Records` code instead of reimplementing the algorithm in JavaScript. The browser still handles the interface and CSV uploads, but Python computes the results and spaCy text similarity.

## Install in your existing Matafound GitHub project

1. Make a copy/backup of your Matafound folder (or use a new Git branch).
2. From this ZIP, copy **`api_server.py`** and **`requirements-integration.txt`** into the repository root (same level as your `src/` folder).
3. Replace your repository's existing **`frontend/`** folder with the `frontend/` folder in this ZIP. The homepage layout, images, forms, styling, and saved-report controls have not been redesigned.
4. Keep your existing Python `src/` and `tests/` unchanged. This ZIP does not include or overwrite those backend files.

Expected layout:

    Matafound/
      api_server.py
      requirements-integration.txt
      frontend/
        index.html
        app.js
        demo.html
        styles.css
        images/
        data/
      src/
        ReadFilter.py
        Scoring.py
        Ranking.py
        Records.py
        text_similarity.py
      tests/

## Run locally on macOS in VS Code Terminal

Open your Matafound repository root in VS Code, then:

    python3 -m venv .venv
    source .venv/bin/activate
    python3 -m pip install -r requirements-integration.txt
    python3 -m spacy download en_core_web_md
    python3 -m uvicorn api_server:app --host 127.0.0.1 --port 8000

Open **http://127.0.0.1:8000/** in your browser. **Do not double-click/open `index.html` using `file://`**, because the frontend now calls a Python API on the server.

To stop the server, press Ctrl+C in the Terminal. Leave it running during the demonstration.

### Demo

1. Open the website and click Matches.
2. Click `Import lost CSV` and upload `frontend/data/lost_reports.csv`.
3. Click `Import found CSV` and upload `frontend/data/found_reports.csv`.
4. Choose a lost report in Matches. The top qualifying found reports come from **Python** scoring and ranking.
5. Visit http://127.0.0.1:8000/api/health to check that the Python server is running.

### How the connection works

- Frontend sends the reports saved in that browser via `POST /api/matches` with `selected_id` and `reports` JSON.
- `api_server.py` converts UI fields to `Records` and calls your team's `ReadFilter.filter`, `Scoring.Scorer`, and `Ranking.rankMatches`.
- It returns up to three results scoring at least 65, including component scores.
- The existing Matches page renders the results; the frontend no longer calculates its own matching scores.
- Python loads spaCy `en_core_web_md` through your existing `src/text_similarity.py`.

### Important scope notes

- No authentication, role-based privacy restrictions, shared storage, or cloud hosting are added. Reports still live in each browser's `localStorage` and are sent to Python when matching is requested. The UI still displays the found-item details as in your original version.
- The backend's original CSV files under `src/data/` remain unchanged. Use the UI's existing CSV import controls to load sample reports into the browser. Newly entered reports are also processed by Python because they are sent to the API.
- Python-side text similarity may produce different scores from the original JavaScript prototype. That is expected and is the purpose of this integration.
- The endpoint is intended for a **local class demonstration**, not public production use. For a real deployment, add persistent shared storage, login, validation, and privacy/access controls.
- If you see `Can't find model en_core_web_md`, run `python3 -m spacy download en_core_web_md` with the virtual environment active and restart the server.
- If port 8000 is in use, change the `--port` value and open the matching URL in the browser.
