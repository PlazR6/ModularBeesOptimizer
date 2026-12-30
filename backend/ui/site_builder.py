"""
Builds the GitHub Pages site into /docs.

Pages can only host static files, so the site runs this same Python package in
the browser with Pyodide: the built site ships the package's source files plus
a manifest, and static/api_pyodide.js (published as api.js) loads them.
"""

import json
import shutil
from pathlib import Path

from backend.constants import DATA_DIR, GUIDE_FILE_TYPES, PAGES_DIR, UI_STATIC_DIR

PACKAGE_DIR = Path(__file__).resolve().parent.parent
PYTHON_SUBDIR = "py"
MANIFEST_NAME = "manifest.json"

# Static files published as-is, and the one that is published under another name.
STATIC_FILES = ("index.html", "style.css", "app.js")
BROWSER_API_FILE = ("api_pyodide.js", "api.js")

# Needed only for the command line and the local server, so not shipped to the browser.
NON_BROWSER_PYTHON = {"main.py", "reports.py", "text_table.py", "ui/server.py", "ui/site_builder.py"}
BROWSER_DATA_FILES = ("comb_outputs.csv",)   # from DATA_DIR


# region Collecting Files
def _browser_files():
    """(source path, path inside the browser's Python root) for every file the browser's Python needs."""
    package_files = [
        (path, f"{PACKAGE_DIR.name}/{path.relative_to(PACKAGE_DIR).as_posix()}")
        for path in sorted(PACKAGE_DIR.rglob("*.py"))
        if path.relative_to(PACKAGE_DIR).as_posix() not in NON_BROWSER_PYTHON
    ]
    data_files = [(DATA_DIR / name, f"{DATA_DIR.name}/{name}") for name in BROWSER_DATA_FILES]
    return package_files + data_files
# endregion Collecting Files


# region Writing Site
def _copy_static_files():
    guide_files = [path.name for pattern in GUIDE_FILE_TYPES for path in UI_STATIC_DIR.glob(pattern)]
    for name in (*STATIC_FILES, *guide_files):
        shutil.copy2(UI_STATIC_DIR / name, PAGES_DIR / name)
    source_name, published_name = BROWSER_API_FILE
    shutil.copy2(UI_STATIC_DIR / source_name, PAGES_DIR / published_name)


def _copy_browser_files(browser_files):
    python_dir = PAGES_DIR / PYTHON_SUBDIR
    shutil.rmtree(python_dir, ignore_errors=True)   # only ever clears the folder this module generates
    for source, destination_name in browser_files:
        destination = python_dir / destination_name
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)


def _write_manifest(browser_files):
    manifest = [destination_name for _, destination_name in browser_files]
    (PAGES_DIR / MANIFEST_NAME).write_text(json.dumps(manifest, indent=2))


def build_site():
    """(Re)generate the GitHub Pages site; returns the folder it was written to."""
    PAGES_DIR.mkdir(exist_ok=True)
    browser_files = _browser_files()
    _copy_static_files()
    _copy_browser_files(browser_files)
    _write_manifest(browser_files)
    (PAGES_DIR / ".nojekyll").touch()   # serve files as-is, no Jekyll processing
    return PAGES_DIR
# endregion Writing Site
