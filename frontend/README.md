# MataFound Sprint 3 – Python-integrated web UI

Open the site by running the Python server from the repository root. See `../README_INTEGRATION.md` for the complete setup steps. The required command is:

    python3 -m uvicorn api_server:app --host 127.0.0.1 --port 8000

Open http://127.0.0.1:8000/ in your browser.

The original HTML/CSS layout, image assets, forms, CSV imports, and Matches page remain in place. `app.js` sends saved lost and found reports to `/api/matches`; your existing Python `ReadFilter`, `Scoring` (including spaCy), and `Ranking` modules calculate results. Reports remain stored in this browser, not a shared database. This is a local demo without login or protected found-report access.

Import sample CSVs from the `data/` folder using the controls on the Matches page. Dates may be `YYYYMMDD` or `YYYY-MM-DD`; two uncertain lost-item locations are separated with `|`.

Do not open the HTML directly from disk: matching requires the Python API to be running.
