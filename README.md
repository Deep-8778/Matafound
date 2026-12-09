# MataFound

MataFound is a lost-and-found matching project for CSUN students. Students can submit lost or found item reports, and the system compares the reports to identify possible matches.

## What we built this semester

- A Python matching system that reads CSV reports, filters by category and date, scores possible matches, and ranks the results.
- Improvements to location and color matching, including nearby buildings, two possible lost-item locations, and related color shades.
- Description similarity using spaCy and unique-feature comparison using spaCy and RapidFuzz.
- A web interface for submitting reports, importing CSV files, and viewing possible matches.
- A FastAPI server that saves submitted reports to CSV files and uses our existing Python matching code rather than a separate JavaScript scoring algorithm.
- Python tests for the matching, filtering, scoring, and ranking components.

## Matching rules

| Criterion | Maximum score |
| --- | ---: |
| Location | 30 |
| Date | 25 |
| Unique features | 20 |
| Description | 15 |
| Color | 10 |
| **Total** | **100** |

The program filters out reports from different categories and found reports dated before the item was lost. It then scores the remaining reports and returns up to three matches with scores of **65 or higher**. When scores are tied, ranking considers unique features, location, date, description, and color in that order.

## Project files

| Path | Purpose |
| --- | --- |
| `frontend/` | HTML, CSS, JavaScript, images, and sample CSV files for the website |
| `api_server.py` | FastAPI endpoints connecting the website to Python matching |
| `src/` | Python report reading, filtering, scoring, ranking, and text similarity |
| `src/data/` | CSV datasets used by the Python program |
| `tests/` | Python test scripts |
| `docs/` | Earlier project documentation |
| `README_INTEGRATION.md` | Details about how the frontend and API work together |

## Run the web application

You need Python 3, with a working internet connection for the initial package and language-model installation.

From the **Matafound repository root**, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-integration.txt
python -m spacy download en_core_web_md
python -m uvicorn api_server:app --host 127.0.0.1 --port 8000
```

Open **http://127.0.0.1:8000/** in your browser while the server is running. Stop it with `Ctrl+C`.

The website must be opened through this Python server for matching to work. Opening `frontend/index.html` directly does not connect it to the API.

## Try the matching demo

1. Open the website and go to **Matches**.
2. Use **Import lost CSV** to load `frontend/data/lost_reports.csv`.
3. Use **Import found CSV** to load `frontend/data/found_reports.csv`.
4. Select a lost report. The page displays the top qualifying results returned by Python.
5. You can also submit a new lost report through **Report Lost Item** and check its matches.

The sample files include black backpacks and silver keys. The larger datasets in `src/data/` can also be imported using the same controls. Reports submitted through the forms, as well as imported reports, are written to CSV files on the Python server. The server reads those saved reports when calculating matches.

To check that the API is running, open **http://127.0.0.1:8000/api/health**. To verify CSV saving, open **http://127.0.0.1:8000/api/reports/counts** or inspect these files after submitting a report:

- `src/data/submitted_lost_reports.csv`
- `src/data/submitted_found_reports.csv`

The saved files use the six original columns: `category,location,color,date,description,UF`. They are created automatically and are ignored by Git. The original sample datasets are not overwritten.

**Demo video:** The team still needs to add a short working video link here before final submission.

## Run the Python program and tests separately

The command-line version uses the CSV files in `src/data/`:

```bash
cd src
python Main.py
cd ..
```

To run the individual test scripts from the repository root:

```bash
python tests/TestMataFound.py
python tests/TestReadFilter.py
python tests/TestScoring.py
python tests/TestRanking.py
```

## Team contributions

- **Aryan:** System design and unique-feature scoring.
- **Deep:** Text similarity and report filtering.
- **Rudra:** Color scoring, report reading and matching work, web UI, and frontend-to-Python integration.
- **Tanu:** Location scoring, ranking, main program, and test files.

## Current limitations and COMP 491 plans

The integrated matching workflow works locally, but this is not yet a deployed campus service. New and imported reports are saved to CSV on the local Python server, and the browser also keeps its own report list for the UI. There is no shared database or user login. The current prototype can display found-report details, so protected access and ownership verification are **not yet implemented**.

For COMP 491, we plan to add shared report storage, user authentication, private found-item handling, ownership verification, and further testing with larger datasets. Those features should not be considered completed in this version.
