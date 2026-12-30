"""
Command line entry point. Run from the project root:

    python -m backend.main material    # regenerate data/material.csv
    python -m backend.main treaters    # regenerate data/treater_combinations.csv
    python -m backend.main analysis    # print analyses of treater_combinations.csv
    python -m backend.main report      # ask for a build, print its materials and bees
    python -m backend.main ui          # open the browser UI (add --port N to change the port)
    python -m backend.main pages       # regenerate the GitHub Pages site in docs/
"""

import argparse
import csv

from backend.build_tables import build_no_treater_table, build_treater_table
from backend.constants import DATA_DIR, MATERIAL_CSV, TREATER_COMBINATIONS_CSV
from backend.reports import ask_build, print_all_analyses, print_bee_report, print_material_report
from backend.text_table import format_table
from backend.ui.server import serve
from backend.ui.site_builder import build_site

MATERIAL_TABLE_MULTIBLOCKS = 5
TREATER_TABLE_MULTIBLOCKS = 1


def save_table(table, path):
    DATA_DIR.mkdir(exist_ok=True)
    print(format_table(table))
    with open(path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=list(table[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(table)


def run_pages():
    print(f"Site written to {build_site()}")


def run_report():
    build = ask_build()
    print_material_report(build)
    print_bee_report(build)


COMMANDS = {
    "material": lambda: save_table(build_no_treater_table(MATERIAL_TABLE_MULTIBLOCKS), MATERIAL_CSV),
    "treaters": lambda: save_table(build_treater_table(TREATER_TABLE_MULTIBLOCKS), TREATER_COMBINATIONS_CSV),
    "analysis": print_all_analyses,
    "report": run_report,
    "pages": run_pages,
    "ui": None,   # needs --port, handled below
}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=COMMANDS)
    parser.add_argument("--port", type=int, default=8000, help="port for the ui command")
    arguments = parser.parse_args()
    if arguments.command == "ui":
        serve(arguments.port)
    else:
        COMMANDS[arguments.command]()
