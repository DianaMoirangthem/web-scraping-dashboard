# WebScope — Web Scraping & Analytics Dashboard

A portfolio-ready Streamlit project that extracts visible content from public webpages using Requests and BeautifulSoup, then lets users explore and export the collected dataset.

Online Dashboard : https://web-scraping-dashboard-5vtnmqzrwojhdvwwkcd485.streamlit.app/

## Features
- URL-based single-page scraping
- Extract page title, headings, paragraphs, hyperlinks and HTML table rows
- Interactive dark dashboard with metrics and charts
- Dataset search and content-type filtering
- CSV export
- Built-in sample dataset

## 1. Requirements
- Python 3.10 or newer
- VS Code
- Internet connection

## 2. Run locally in VS Code

Open this folder in VS Code. Open Terminal → New Terminal and run:

### Windows PowerShell
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### Windows Command Prompt
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL, usually http://localhost:8501. Open it in your browser.

## 3. Deploy online with Streamlit Community Cloud
1. Create a GitHub account if you do not already have one.
2. Create a new public GitHub repository, for example `webscope-scraping-dashboard`.
3. Upload all project files and folders from this project. Keep `.streamlit/config.toml`.
4. Visit https://share.streamlit.io/ and sign in with GitHub.
5. Select **Create app**, choose your repository, branch, and `app.py`.
6. Click **Deploy**. Streamlit will install packages from `requirements.txt`.
7. Your dashboard will receive a public URL that you can add to your resume.

## 4. Example URLs for practice
Use public pages that permit automated access. For learning, you can try:
- https://example.com
- https://quotes.toscrape.com/
- https://books.toscrape.com/

Always check each site's terms and robots.txt before scraping. Sites may change or restrict access.

## 5. Project structure
```text
web_scraping_dashboard/
├── app.py
├── scraper.py
├── requirements.txt
├── README.md
└── .streamlit/
    └── config.toml
```

## 6. WebScope — Web Scraping & Analytics Dashboard | Python, BeautifulSoup, Requests, Pandas, Streamlit
- Built a Streamlit web application to collect structured content from public webpages using Python Requests and BeautifulSoup.
- Extracted page titles, headings, paragraphs, hyperlinks and HTML table rows into a Pandas dataset.
- Developed an interactive dark-themed dashboard with data summaries, visualizations, filtering and CSV export.
- Deployed the application online using Streamlit Community Cloud.

## Responsible use
This starter application performs a single-page request. It does not crawl multiple pages, log in, bypass CAPTCHAs, defeat paywalls, or evade access controls. Review site terms and robots.txt, use reasonable request rates, and collect only data you are permitted to use.


## Upload your own CSV
Open **Dataset explorer** in the sidebar and use **Upload a CSV dataset** to load a `.csv` file. The dashboard will display the rows and columns, support search/filtering, and let you export the filtered result.
