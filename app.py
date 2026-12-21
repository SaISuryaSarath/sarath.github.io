"""Sai Surya Sarath Ajjarapu — Interactive Portfolio Web App.

Run locally:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000
"""

from __future__ import annotations

import json
import os
from pathlib import Path

from flask import Flask, abort, jsonify, render_template

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "portfolio.json"

app = Flask(
    __name__,
    template_folder=str(BASE_DIR / "templates"),
    static_folder=str(BASE_DIR / "static"),
)


def load_portfolio_data() -> dict:
    """Read structured resume data from data/portfolio.json."""
    with DATA_PATH.open("r", encoding="utf-8") as handle:
        return json.load(handle)


@app.get("/api/portfolio")
def portfolio_api():
    """Expose portfolio resume data as JSON for client-side navigation."""
    return jsonify(load_portfolio_data())


@app.get("/")
@app.get("/<path:route>")
def app_shell(route: str = ""):
    """Serve the single-page portfolio app shell for all client routes."""
    if route.startswith("api/"):
        abort(404)
    data = load_portfolio_data()
    base_path = app.config.get("BASE_PATH", "")
    return render_template("index.html", portfolio=data, initial_route=route, base_path=base_path)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    debug = os.environ.get("FLASK_DEBUG", "0").lower() in {"1", "true", "yes"}
    app.run(host="0.0.0.0", port=port, debug=debug)
