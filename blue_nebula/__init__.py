from pathlib import Path


def setup(app):
    app.add_html_theme("blue_nebula", Path(__file__).parent)
    return {"version": "0.1.0", "parallel_read_safe": True}
