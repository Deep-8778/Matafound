# MataFound

COMP 490 · Sprint 3 web interface

## Open the site

Download the project folder and open `index.html` in a browser. No setup is needed to view the current frontend.

## Pages

- **Home:** Report a lost item, report a found item, or open your matches.
- **Report Lost / Report Found:** Enter a category, color, location, date, description, and optional identifying details.
- **Matches:** Shows the selected report beside its top three possible matches. Click another report's tab to compare it instead.
- **My Reports:** View, compare, or remove reports added in this browser.

## Add more reports

1. Fill out a lost or found report form. It is saved in your browser.
2. On the Matches page, use **Load example reports** for sample data.
3. For larger datasets, use **Import lost CSV** or **Import found CSV**. Each button accepts a normal CSV file. A separate file can be imported for each type.

CSV column names: `category,location,color,date,description,UF`

`UF` means unique features and is optional. A lost report can list two possible buildings in one location field separated by `|`. A found report should contain one location. Dates can be `YYYYMMDD` or `YYYY-MM-DD`. Use quotes around descriptions containing commas.

The `data/` folder contains small CSV files you can import to try the interface.

## Project files

- `index.html` contains the page structure.
- `styles.css` contains the website styles and mobile layouts.
- `app.js` handles navigation, saved reports, and the sample matching screen.
- `images/` contains the homepage illustrations.
- `demo.html` is a single-file version for opening the UI without the other files.

## Current implementation

This is the web frontend for Sprint 3. Reports are currently saved in browser local storage. The interface can import CSV reports and show a comparison view, but the match scoring shown in the browser is a JavaScript demonstration of the scoring rules. It is **not yet connected** to the existing Python matcher or shared database. Connecting those systems is the next development step.

## For the team

To add new functionality, edit `index.html`, `styles.css`, or `app.js`. Keep the `images/` folder next to the HTML. The standalone `demo.html` is generated from these files and should be refreshed after edits.
