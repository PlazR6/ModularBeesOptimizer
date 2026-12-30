"""Plain-text tables for the terminal: a list of row dicts in, aligned text out."""

import math

MAX_DECIMALS = 2


def _decimals_needed(values):
    """The fewest decimals (1 to MAX_DECIMALS) that show every value the way MAX_DECIMALS would."""
    trimmed = [f"{value:.{MAX_DECIMALS}f}".rstrip("0") for value in values if math.isfinite(value)]
    return max([1, *(len(text.partition(".")[2]) for text in trimmed)])


def _column_cells(values):
    """The text of every value in one column; floats share the same number of decimals."""
    decimals = _decimals_needed([value for value in values if isinstance(value, float)])
    return [f"{value:.{decimals}f}" if isinstance(value, float) else str(value) for value in values]


def format_table(rows, columns=None):
    """Right-aligned text table of `rows` (dicts), showing `columns` (default: every key of the first row)."""
    columns = columns or list(rows[0])
    aligned_columns = []
    for column in columns:
        cells = [column, *_column_cells([row[column] for row in rows])]
        width = max(len(cell) for cell in cells)
        aligned_columns.append([cell.rjust(width) for cell in cells])
    return "\n".join("  ".join(line) for line in zip(*aligned_columns))
