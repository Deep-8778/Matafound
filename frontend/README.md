# MataFound web interface

The frontend contains the pages students use to report lost and found items and check potential matches. It uses HTML, CSS, and JavaScript, while Python calculates the matching scores through the FastAPI server.

## Files

- `index.html` — page content and forms.
- `styles.css` — layout, styling, and responsive design.
- `app.js` — form interactions, CSV imports, saved reports, and API requests.
- `images/` — homepage illustrations.
- `data/` — small CSV datasets for testing.
- `demo.html` — standalone HTML copy of the interface, also using the API for matching.

## Open the website

Start the Python server from the repository root:

```bash
source .venv/bin/activate
python -m uvicorn api_server:app --host 127.0.0.1 --port 8000
```

Then open **http://127.0.0.1:8000/**. The API must be running to calculate matches.

## Try it

Go to **Matches**, import `data/lost_reports.csv` as lost reports and `data/found_reports.csv` as found reports, then select a lost report. You can also use **Report Lost Item** and **Report Found Item** to add reports manually.

The UI saves reports in the current browser's local storage. It does not sync between computers, provide user accounts, or restrict access to found-report details yet.

See the main `README.md` and `README_INTEGRATION.md` for setup details and the matching process.
