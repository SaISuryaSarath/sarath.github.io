# Sai Surya Sarath Ajjarapu — Interactive Portfolio App

A clean, modern, app-style portfolio built with **Python (Flask), HTML, CSS, and vanilla JavaScript**. Instead of one long scrolling page, clicking any section redirects smoothly to its own focused view (`/overview`, `/about`, `/skills`, `/projects`, `/projects/<id>`, `/education`, `/contact`) with History API routing, animated transitions, and a quick-jump command palette (`Ctrl K`).

All resume content lives in a single editable file: [data/portfolio.json](data/portfolio.json).

## Project Structure

```text
sarath_animated_portfolio/
├── app.py                  # Flask server, /api/portfolio JSON endpoint, SPA shell routing
├── data/
│   └── portfolio.json      # Structured resume data (profile, skills, projects, education, contact)
├── templates/
│   └── index.html          # App shell with sidebar, topbar, mobile dock & command palette
├── static/
│   ├── css/style.css       # Dark/light design system, smooth transitions & responsive layout
│   └── js/app.js           # Client-side router, view renderers, filters, search & copy helpers
├── requirements.txt        # Python dependencies
└── .gitignore
```

## Included Features

- **App-style navigation**: Desktop sidebar with sliding active indicator + mobile bottom navigation dock
- **Smooth view transitions**: Redirects seamlessly between dedicated views for Overview, About, Skills, Projects, Education, and Contact
- **Interactive Skills Explorer**: Filter across all 8 resume categories and live-search any skill or tool
- **Project Case Studies**: Dedicated view per project with workflow pipeline, all resume highlights, metrics, and direct GitHub link
- **Direct Contact View**: Clean contact details only (email, phone, location, GitHub, LinkedIn, portfolio URL) with one-click copy — no forms or callback requests
- **Quick Jump (`Ctrl K` / `Cmd K`)**: Instant search across views, skills, projects, and actions (plus `1`–`6` keyboard shortcuts)
- **Light / Dark Theme**: No-flash theme loading with saved browser preference and `prefers-reduced-motion` support

## Run Locally

1. Install Python 3.10 or newer.
2. Open a terminal inside this folder and activate a virtual environment (recommended):

   **Windows PowerShell**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

   **macOS / Linux**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the server:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` in your browser.

## Updating Your Resume Details

Edit [data/portfolio.json](data/portfolio.json) to update your summary, skills, projects, education, leadership roles, or contact details — no HTML/CSS edits needed.

## Deployment Note

For production hosting, run the app with a WSGI server such as **Gunicorn** (Linux) or **Waitress** (Windows), e.g.:

```bash
gunicorn app:app --bind 0.0.0.0:${PORT:-5000}
```
