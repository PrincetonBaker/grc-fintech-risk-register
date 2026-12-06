#!/usr/bin/env python3
"""Build the Meridian Street Valuation example risk-assessment workbook.

All inputs come from register_data.py and are fictional. Running this script
only writes a local .xlsx file. It does not scan networks, call APIs, or
publish anything.

Usage (from the project root):

    python3 src/build_register.py
"""

from __future__ import annotations

import sys
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.chart.label import DataLabelList
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Protection, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.page import PageMargins

# Allow running from project root or from src/.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from register_data import (  # noqa: E402
    ACCEPTANCE,
    ASSESSMENT,
    ASSETS,
    CONTROLS,
    CONTROL_EFFECTIVENESS,
    DATA_TYPES,
    FRAMEWORK_MAP,
    IMPACT,
    LIKELIHOOD,
    PROGRAM_METRICS,
    RATING_BANDS,
    RESIDUAL_RULES,
    RISKS,
    ce_label,
    inherent_score,
    rating,
    residual_score,
)

OUTPUT = ROOT / "output" / "MSV_Risk_Assessment_and_Register.xlsx"

# Palette
NAVY = "1B365D"
NAVY2 = "243E6A"
SLATE = "334155"
TEAL = "0F766E"
GOLD = "B45309"
BANNER_BG = "FDE68A"
BANNER_FG = "78350F"
WHITE = "FFFFFF"
LIGHT = "F8FAFC"
ZEBRA = "F1F5F9"
HEADER_BG = "1B365D"
THIN = "CBD5E1"
CRIT_BG, CRIT_FG = "FEE2E2", "9B1C1C"
HIGH_BG, HIGH_FG = "FFEDD5", "C2410C"
MED_BG, MED_FG = "FEF3C7", "A16207"
LOW_BG, LOW_FG = "D1FAE5", "047857"
ACCEPT_BG = "E0F2FE"
MITIGATE_BG = "EDE9FE"

thin = Border(
    left=Side(style="thin", color=THIN),
    right=Side(style="thin", color=THIN),
    top=Side(style="thin", color=THIN),
    bottom=Side(style="thin", color=THIN),
)
thick_bottom = Border(
    left=Side(style="thin", color=THIN),
    right=Side(style="thin", color=THIN),
    top=Side(style="thin", color=THIN),
    bottom=Side(style="medium", color=NAVY),
)

font_title = Font(name="Calibri", size=18, bold=True, color=NAVY)
font_section = Font(name="Calibri", size=13, bold=True, color=NAVY)
font_header = Font(name="Calibri", size=9, bold=True, color=WHITE)
font_body = Font(name="Calibri", size=10, color="1E293B")
font_small = Font(name="Calibri", size=9, color=SLATE)
font_banner = Font(name="Calibri", size=10, bold=True, color=BANNER_FG)
font_link = Font(name="Calibri", size=10, color="1D4ED8", underline="single")
wrap = Alignment(wrap_text=True, vertical="top")
wrap_center = Alignment(wrap_text=True, vertical="center", horizontal="center")
left_center = Alignment(wrap_text=True, vertical="center", horizontal="left")


def fill(hex_color: str) -> PatternFill:
    return PatternFill("solid", fgColor=hex_color)


def rating_fill(value: str) -> PatternFill:
    return {
        "Critical": fill(CRIT_BG),
        "High": fill(HIGH_BG),
        "Medium": fill(MED_BG),
        "Low": fill(LOW_BG),
    }.get(value, fill(WHITE))


def rating_font(value: str) -> Font:
    color = {
        "Critical": CRIT_FG,
        "High": HIGH_FG,
        "Medium": MED_FG,
        "Low": LOW_FG,
    }.get(value, "1E293B")
    return Font(name="Calibri", size=10, bold=True, color=color)


def apply_page(ws, title: str, landscape: bool = False) -> None:
    ws.page_setup.orientation = "landscape" if landscape else "portrait"
    ws.page_setup.paperSize = ws.PAPERSIZE_LETTER
    ws.page_setup.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0
    ws.page_setup.horizontalCentered = True
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_margins = PageMargins(left=0.5, right=0.5, top=0.75, bottom=0.75, header=0.3, footer=0.3)
    ws.oddHeader.left.text = ASSESSMENT["classification"]
    ws.oddHeader.left.font = "Calibri"
    ws.oddHeader.left.size = 8
    ws.oddFooter.left.text = f"{title} | {ASSESSMENT['company_short']} | v{ASSESSMENT['version']}"
    ws.oddFooter.right.text = "Page &P of &N"
    ws.print_title_rows = "1:2"
    ws.sheet_view.showGridLines = False
    ws.freeze_panes = "A3"
    ws.sheet_view.zoomScale = 100


def banner(ws, row: int, last_col: int) -> None:
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=last_col)
    cell = ws.cell(row, 1, ASSESSMENT["classification"])
    cell.font = font_banner
    cell.fill = fill(BANNER_BG)
    cell.alignment = Alignment(horizontal="center", vertical="center")
    for col in range(1, last_col + 1):
        ws.cell(row, col).fill = fill(BANNER_BG)
        ws.cell(row, col).border = thin
    ws.row_dimensions[row].height = 20


def header_row(ws, row: int, headers: list[str]) -> None:
    for col, text in enumerate(headers, 1):
        cell = ws.cell(row, col, text)
        cell.font = font_header
        cell.fill = fill(HEADER_BG)
        cell.alignment = Alignment(wrap_text=True, vertical="center", horizontal="center")
        cell.border = thin
    ws.row_dimensions[row].height = 28
    ws.auto_filter.ref = f"A{row}:{get_column_letter(len(headers))}{row}"
    ws.auto_filter.ref = None  # set later once last row is known


def set_filter(ws, header_row_idx: int, last_row: int, n_cols: int) -> None:
    ws.auto_filter.ref = f"A{header_row_idx}:{get_column_letter(n_cols)}{last_row}"


def widths(ws, mapping: dict[int, float]) -> None:
    for col, width in mapping.items():
        ws.column_dimensions[get_column_letter(col)].width = width


def style_body(cell, zebra: bool = False, center: bool = False) -> None:
    cell.font = font_body
    cell.alignment = wrap_center if center else wrap
    cell.border = thin
    if zebra:
        cell.fill = fill(ZEBRA)


def add_rating_cf(ws, cells: str) -> None:
    ws.conditional_formatting.add(cells, FormulaRule(formula=[f'ISNUMBER(SEARCH("Critical",{cells.split(":")[0]}))'], fill=fill(CRIT_BG), font=Font(name="Calibri", bold=True, color=CRIT_FG)))
    # CellIsRule with text doesn't work well for contains; use formula on each rating
    for label, bg, fg in (
        ("Critical", CRIT_BG, CRIT_FG),
        ("High", HIGH_BG, HIGH_FG),
        ("Medium", MED_BG, MED_FG),
        ("Low", LOW_BG, LOW_FG),
    ):
        first = cells.split(":")[0]
        ws.conditional_formatting.add(
            cells,
            FormulaRule(
                formula=[f'{first}="{label}"'],
                fill=fill(bg),
                font=Font(name="Calibri", size=10, bold=True, color=fg),
            ),
        )


def add_score_cf(ws, cells: str) -> None:
    # 17-25 Critical, 10-16 High, 5-9 Medium, 1-4 Low
    ws.conditional_formatting.add(cells, CellIsRule(operator="greaterThanOrEqual", formula=["17"], fill=fill(CRIT_BG), font=Font(name="Calibri", bold=True, color=CRIT_FG)))
    ws.conditional_formatting.add(cells, CellIsRule(operator="between", formula=["10", "16"], fill=fill(HIGH_BG), font=Font(name="Calibri", bold=True, color=HIGH_FG)))
    ws.conditional_formatting.add(cells, CellIsRule(operator="between", formula=["5", "9"], fill=fill(MED_BG), font=Font(name="Calibri", bold=True, color=MED_FG)))
    ws.conditional_formatting.add(cells, CellIsRule(operator="between", formula=["1", "4"], fill=fill(LOW_BG), font=Font(name="Calibri", bold=True, color=LOW_FG)))


def write_cover(ws) -> None:
    apply_page(ws, "Cover", landscape=False)
    ws.freeze_panes = "A1"
    ws.print_title_rows = None
    widths(ws, {1: 28, 2: 88})
    banner(ws, 1, 2)
    ws.merge_cells("A3:B3")
    ws["A3"] = ASSESSMENT["company"]
    ws["A3"].font = font_title
    ws["A3"].alignment = left_center
    ws.row_dimensions[3].height = 28
    ws.merge_cells("A4:B4")
    ws["A4"] = ASSESSMENT["document_title"]
    ws["A4"].font = Font(name="Calibri", size=16, bold=True, color=TEAL)
    ws.merge_cells("A5:B5")
    ws["A5"] = "Fictional property-valuation fintech — Get Hired Month Project 5 work sample"
    ws["A5"].font = font_small

    meta = [
        ("Document version", ASSESSMENT["version"]),
        ("Assessment (as-of) date", ASSESSMENT["assessment_date_long"]),
        ("Period covered (example)", f"{ASSESSMENT['period_start']} to {ASSESSMENT['period_end']}"),
        ("Next program review", ASSESSMENT["next_program_review"]),
        ("Author", f"{ASSESSMENT['author']} — {ASSESSMENT['author_role']}"),
        ("Example approver", f"{ASSESSMENT['approver_name']}, {ASSESSMENT['approver_title']}"),
        ("Scoring method", "Defined 5×5 qualitative rubric. Score = likelihood × impact (1–25). Inherent and residual scores are calculated with spreadsheet formulas on the Risk Register sheet."),
        ("Scope", ASSESSMENT["scope"]),
        ("Purpose", "Identify material information-security and privacy risks to a fictional property-valuation fintech, evaluate whether existing controls actually work, score inherent and residual risk against a documented rubric, record owners and treatment decisions, and formally accept one residual risk with a sign-off and review date."),
        ("Related documents", "docs/methodology.md, docs/company_profile.md, docs/executive_summary.md, docs/risk_acceptance_memo.md. This workbook is generated by src/build_register.py."),
        ("Disclaimer", ASSESSMENT["disclaimer"]),
    ]
    r = 7
    for label, value in meta:
        ws.cell(r, 1, label).font = Font(name="Calibri", size=10, bold=True, color=WHITE)
        ws.cell(r, 1).fill = fill(NAVY)
        ws.cell(r, 1).alignment = wrap
        ws.cell(r, 1).border = thin
        ws.cell(r, 2, value).font = font_body
        ws.cell(r, 2).alignment = wrap
        ws.cell(r, 2).border = thin
        if label == "Disclaimer":
            ws.cell(r, 2).fill = fill(BANNER_BG)
            ws.cell(r, 2).font = Font(name="Calibri", size=10, italic=True, color=BANNER_FG)
        ws.row_dimensions[r].height = 48 if label in {"Scope", "Purpose", "Disclaimer", "Scoring method"} else 28
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 1, "Workbook contents").font = font_section
    r += 1
    contents = [
        ("Cover", "Purpose, scope, version, and the example-data disclaimer."),
        ("Rubric", "Likelihood, impact, control-effectiveness, residual-scoring rules, and risk appetite."),
        ("Assets and Data", "In-scope assets and data types, including GLBA NPI, photos, and AVM artifacts."),
        ("Risk Register", "Ten scored threat scenarios, owners, treatments, and formulas for scores and ratings."),
        ("Control Evaluation", "Existing controls for each risk, with design and operating-effectiveness notes."),
        ("Acceptance Record", "Formal acceptance of RISK-02, including compensating controls, sign-off, and review date."),
        ("Dashboard", "Counts, residual heat map, and example program metrics. Counts use spreadsheet formulas."),
        ("Framework Map", "GLBA, CCPA/CPRA, GDPR, NIST CSF 2.0, NIST RMF, ISO 27001, SOC 2, and ISO 42001."),
    ]
    header_row(ws, r, ["Sheet", "What it contains"])
    start = r
    r += 1
    for i, (name, desc) in enumerate(contents):
        style_body(ws.cell(r, 1, name), zebra=i % 2 == 1)
        ws.cell(r, 1).font = Font(name="Calibri", size=10, bold=True, color=NAVY)
        style_body(ws.cell(r, 2, desc), zebra=i % 2 == 1)
        ws.row_dimensions[r].height = 20
        r += 1
    set_filter(ws, start, r - 1, 2)

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 1, "How to use the formulas").font = font_section
    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(
        r,
        1,
        "On the Risk Register sheet, inherent and residual scores are Excel formulas (likelihood × impact). "
        "Ratings are Excel nested IF formulas against the bands on the Rubric sheet. If you change a likelihood "
        "or impact value, the score, rating, and Dashboard counts recalculate. Control-effectiveness scores are "
        "inputs (judgment), not formulas, because residual likelihood is not a mechanical discount of inherent likelihood.",
    ).alignment = wrap
    ws.cell(r, 1).font = font_body
    ws.row_dimensions[r].height = 60
    ws.row_dimensions[1].height = 22


def write_rubric(ws) -> None:
    apply_page(ws, "Rubric", landscape=True)
    widths(ws, {1: 14, 2: 22, 3: 110, 4: 36, 5: 36})
    banner(ws, 1, 5)
    ws.merge_cells("A2:E2")
    ws["A2"] = "Scoring rubric and risk-appetite rules (defined for this assessment)"
    ws["A2"].font = font_section

    # Likelihood
    r = 3
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=3)
    ws.cell(r, 1, "Likelihood scale").font = font_section
    r = 4
    header_row(ws, r, ["Score", "Label", "Criteria", "", ""])
    # don't leave empty headers messy — use 3 cols only visually
    ws.cell(r, 4).fill = fill(HEADER_BG)
    ws.cell(r, 5).fill = fill(HEADER_BG)
    r = 5
    for i, row in enumerate(LIKELIHOOD):
        style_body(ws.cell(r, 1, row["score"]), zebra=i % 2 == 1, center=True)
        style_body(ws.cell(r, 2, row["label"]), zebra=i % 2 == 1)
        style_body(ws.cell(r, 3, row["criteria"]), zebra=i % 2 == 1)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 28
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.cell(r, 1, "Impact scale (use the highest applicable dimension: confidentiality, integrity, availability, regulatory, customer, or financial)").font = font_section
    r += 1
    header_row(ws, r, ["Score", "Label", "Criteria", "", ""])
    ws.cell(r, 4).fill = fill(HEADER_BG)
    ws.cell(r, 5).fill = fill(HEADER_BG)
    r += 1
    for i, row in enumerate(IMPACT):
        style_body(ws.cell(r, 1, row["score"]), zebra=i % 2 == 1, center=True)
        style_body(ws.cell(r, 2, row["label"]), zebra=i % 2 == 1)
        style_body(ws.cell(r, 3, row["criteria"]), zebra=i % 2 == 1)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 36
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.cell(r, 1, "Inherent and residual rating bands (score = likelihood × impact)").font = font_section
    r += 1
    header_row(ws, r, ["Min", "Max", "Rating", "Required action", ""])
    ws.cell(r, 5).fill = fill(HEADER_BG)
    band_start = r + 1
    r += 1
    for i, row in enumerate(RATING_BANDS):
        style_body(ws.cell(r, 1, row["min"]), zebra=False, center=True)
        style_body(ws.cell(r, 2, row["max"]), center=True)
        c = ws.cell(r, 3, row["rating"])
        style_body(c, center=True)
        c.fill = rating_fill(row["rating"])
        c.font = rating_font(row["rating"])
        style_body(ws.cell(r, 4, row["action"]))
        ws.merge_cells(start_row=r, start_column=4, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 36
        r += 1
    # Named ranges for rating formula documentation
    ws.cell(band_start, 1).comment  # no-op to keep linters calm if any

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.cell(r, 1, "Control-effectiveness scale (judgment input, not a formula)").font = font_section
    r += 1
    header_row(ws, r, ["Score", "Label", "Criteria", "", ""])
    ws.cell(r, 4).fill = fill(HEADER_BG)
    ws.cell(r, 5).fill = fill(HEADER_BG)
    r += 1
    for i, row in enumerate(CONTROL_EFFECTIVENESS):
        style_body(ws.cell(r, 1, row["score"]), zebra=i % 2 == 1, center=True)
        style_body(ws.cell(r, 2, row["label"]), zebra=i % 2 == 1)
        style_body(ws.cell(r, 3, row["criteria"]), zebra=i % 2 == 1)
        ws.merge_cells(start_row=r, start_column=3, end_row=r, end_column=5)
        ws.row_dimensions[r].height = 32
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.cell(r, 1, "Residual scoring rules").font = font_section
    r += 1
    for i, rule in enumerate(RESIDUAL_RULES, 1):
        style_body(ws.cell(r, 1, i), center=True)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
        style_body(ws.cell(r, 2, rule))
        ws.row_dimensions[r].height = 28
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=5)
    ws.cell(r, 1, "Treatment options").font = font_section
    r += 1
    treatments = [
        ("Mitigate", "Reduce likelihood or impact with additional or improved controls. Requires a plan, owner, and target date."),
        ("Accept", "Formally take residual risk with compensating controls, a CISO and business-owner sign-off, and a review date. Used once in this register (RISK-02)."),
        ("Transfer", "Share residual risk contractually or through insurance. Transfer does not remove regulatory accountability."),
        ("Avoid", "Stop the activity or dependency that creates the risk."),
    ]
    header_row(ws, r, ["Treatment", "Meaning", "", "", ""])
    for col in range(3, 6):
        ws.cell(r, col).fill = fill(HEADER_BG)
    r += 1
    for i, (name, meaning) in enumerate(treatments):
        style_body(ws.cell(r, 1, name), center=True)
        if name == "Accept":
            ws.cell(r, 1).fill = fill(ACCEPT_BG)
        elif name == "Mitigate":
            ws.cell(r, 1).fill = fill(MITIGATE_BG)
        ws.merge_cells(start_row=r, start_column=2, end_row=r, end_column=5)
        style_body(ws.cell(r, 2, meaning))
        ws.row_dimensions[r].height = 28
        r += 1


REGISTER_HEADERS = [
    "Risk ID",
    "Title",
    "Threat scenario (example)",
    "Threat source",
    "Vulnerability / control gap",
    "Assets",
    "Data types",
    "Existing controls (summary)",
    "Inherent L",
    "Inherent I",
    "Inherent score",
    "Inherent rating",
    "Control effectiveness",
    "Residual L",
    "Residual I",
    "Residual score",
    "Residual rating",
    "Treatment",
    "Treatment plan / decision",
    "Owner",
    "Target or review date",
    "Status",
    "Frameworks",
    "Scoring notes",
]


def write_assets(ws) -> None:
    apply_page(ws, "Assets and Data", landscape=True)
    widths(ws, {1: 12, 2: 42, 3: 22, 4: 36, 5: 28, 6: 36, 7: 14, 8: 55})
    banner(ws, 1, 8)
    ws.merge_cells("A2:H2")
    ws["A2"] = "In-scope assets (example inventory — fictional environment)"
    ws["A2"].font = font_section
    headers = ["Asset ID", "Asset", "Type", "Owner (example)", "Environment (example)", "Data types", "Criticality", "Notes"]
    header_row(ws, 3, headers)
    r = 4
    for i, a in enumerate(ASSETS):
        zebra = i % 2 == 1
        for col, val in enumerate(
            [a["id"], a["name"], a["type"], a["owner"], a["env"], a["data"], a["criticality"], a["notes"]],
            1,
        ):
            style_body(ws.cell(r, col, val), zebra=zebra, center=(col in {1, 7}))
            if col == 7:
                if val == "Critical":
                    ws.cell(r, col).fill = fill(CRIT_BG)
                    ws.cell(r, col).font = rating_font("Critical")
                elif val == "High":
                    ws.cell(r, col).fill = fill(HIGH_BG)
                    ws.cell(r, col).font = rating_font("High")
                elif val == "Medium":
                    ws.cell(r, col).fill = fill(MED_BG)
                    ws.cell(r, col).font = rating_font("Medium")
        ws.row_dimensions[r].height = 48
        r += 1
    last_asset = r - 1
    set_filter(ws, 3, last_asset, 8)

    r += 2
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=8)
    ws.cell(r, 1, "Data types (example — labeled as example data throughout)").font = font_section
    r += 1
    data_headers = ["Data ID", "Data type", "Classification", "Primary regulations", "Examples (fictional)", "Stores", "Notes", ""]
    header_row(ws, r, data_headers)
    ws.cell(r, 8).fill = fill(HEADER_BG)
    data_header_row = r
    r += 1
    first_data = r
    for i, d in enumerate(DATA_TYPES):
        zebra = i % 2 == 1
        vals = [d["id"], d["name"], d["classification"], d["regs"], d["examples"], d["stores"], d["notes"], ""]
        for col, val in enumerate(vals, 1):
            style_body(ws.cell(r, col, val if val else None), zebra=zebra)
        ws.merge_cells(start_row=r, start_column=7, end_row=r, end_column=8)
        ws.row_dimensions[r].height = 56
        r += 1
    set_filter(ws, data_header_row, r - 1, 8)
    # freeze stays A3 so asset headers stay visible; acceptable


def rating_formula(score_cell: str) -> str:
    return (
        f'IF({score_cell}="","",'
        f'IF({score_cell}>=17,"Critical",'
        f'IF({score_cell}>=10,"High",'
        f'IF({score_cell}>=5,"Medium",'
        f'IF({score_cell}>=1,"Low","")))))'
    )


def write_register(ws) -> None:
    apply_page(ws, "Risk Register", landscape=True)
    # 24 columns
    col_w = {
        1: 12, 2: 28, 3: 46, 4: 22, 5: 32, 6: 16, 7: 18, 8: 32,
        9: 11, 10: 11, 11: 12, 12: 13, 13: 16, 14: 11, 15: 11,
        16: 12, 17: 13, 18: 12, 19: 36, 20: 28, 21: 14, 22: 24, 23: 32, 24: 32,
    }
    widths(ws, col_w)
    banner(ws, 1, 24)
    ws.merge_cells("A2:X2")
    ws["A2"] = (
        "Risk register — 10 example threat scenarios. Inherent score (col K) and residual score (col P) are "
        "formulas (L×I). Ratings (cols L and Q) are formulas against the rubric bands. Change L or I and the "
        "Dashboard will recalculate. All findings are fictional."
    )
    ws["A2"].font = font_small
    ws["A2"].alignment = wrap
    ws.row_dimensions[2].height = 28
    header_row(ws, 3, REGISTER_HEADERS)
    first_data = 4
    for i, risk in enumerate(RISKS):
        r = first_data + i
        # A-H text
        values_pre = [
            risk["id"],
            risk["title"],
            risk["scenario"],
            risk["threat_source"],
            risk["vulnerability"],
            risk["assets"],
            risk["data_types"],
            risk["existing_controls"],
        ]
        for col, val in enumerate(values_pre, 1):
            style_body(ws.cell(r, col, val))
        # I, J inherent L/I inputs
        style_body(ws.cell(r, 9, risk["inh_l"]), center=True)
        style_body(ws.cell(r, 10, risk["inh_i"]), center=True)
        # K formula inherent score
        k = ws.cell(r, 11, f"=I{r}*J{r}")
        style_body(k, center=True)
        k.number_format = "0"
        # L formula inherent rating
        lcell = ws.cell(r, 12, f"={rating_formula(f'K{r}')}")
        style_body(lcell, center=True)
        # M CE
        style_body(ws.cell(r, 13, ce_label(risk["ce"])), center=True)
        # N, O residual L/I
        style_body(ws.cell(r, 14, risk["res_l"]), center=True)
        style_body(ws.cell(r, 15, risk["res_i"]), center=True)
        # P, Q residual score and rating
        p = ws.cell(r, 16, f"=N{r}*O{r}")
        style_body(p, center=True)
        p.number_format = "0"
        q = ws.cell(r, 17, f"={rating_formula(f'P{r}')}")
        style_body(q, center=True)
        # R-X
        treat = ws.cell(r, 18, risk["treatment"])
        style_body(treat, center=True)
        if risk["treatment"] == "Accept":
            treat.fill = fill(ACCEPT_BG)
            treat.font = Font(name="Calibri", size=10, bold=True, color="075985")
        else:
            treat.fill = fill(MITIGATE_BG)
            treat.font = Font(name="Calibri", size=10, bold=True, color="5B21B6")
        for col, val in enumerate(
            [risk["plan"], risk["owner"], risk["target"], risk["status"], risk["frameworks"], risk["notes"]],
            19,
        ):
            style_body(ws.cell(r, col, val))
        ws.row_dimensions[r].height = 92
        # light zebra on text columns only when not specially filled
        if i % 2 == 1:
            for col in (1, 2, 3, 4, 5, 6, 7, 8, 19, 20, 21, 22, 23, 24):
                if ws.cell(r, col).fill.fgColor is None or ws.cell(r, col).fill.fgColor.rgb in {"00000000", "FFFFFFFF"}:
                    ws.cell(r, col).fill = fill(ZEBRA)
    last = first_data + len(RISKS) - 1
    set_filter(ws, 3, last, 24)
    add_score_cf(ws, f"K{first_data}:K{last}")
    add_score_cf(ws, f"P{first_data}:P{last}")
    add_rating_cf(ws, f"L{first_data}:L{last}")
    add_rating_cf(ws, f"Q{first_data}:Q{last}")

    # Data validation
    dv_l = DataValidation(type="whole", operator="between", formula1="1", formula2="5", allow_blank=False, error="Enter a likelihood or impact from 1 to 5.", errorTitle="Out of range", prompt="Score 1–5 using the Rubric sheet.", promptTitle="Rubric")
    dv_l.add(f"I{first_data}:J{last}")
    dv_l.add(f"N{first_data}:O{last}")
    ws.add_data_validation(dv_l)
    dv_t = DataValidation(type="list", formula1='"Mitigate,Accept,Transfer,Avoid"', allow_blank=False)
    dv_t.add(f"R{first_data}:R{last}")
    ws.add_data_validation(dv_t)

    # Pre-compute check row so a reviewer can see formula results should match expected
    check_row = last + 2
    ws.merge_cells(start_row=check_row, start_column=1, end_row=check_row, end_column=8)
    ws.cell(
        check_row,
        1,
        "Integrity check (example): expected inherent scores are 20, 12, 15, 15, 15, 16, 15, 12, 16, 15. "
        "Expected residual scores are 10, 12, 10, 8, 8, 12, 8, 9, 12, 10. "
        f"Register residual High count (formula): =COUNTIF(Q{first_data}:Q{last},\"High\")  |  "
        f"Accepted count: =COUNTIF(R{first_data}:R{last},\"Accept\")",
    ).font = font_small
    ws.row_dimensions[check_row].height = 32
    # Actual formula cells for the check, placed to the right so Dashboard can also independently COUNTIF
    ws.cell(check_row, 16, f'=COUNTIF(Q{first_data}:Q{last},"High")')
    ws.cell(check_row, 16).font = font_small
    ws.cell(check_row, 17, f'=COUNTIF(Q{first_data}:Q{last},"Critical")')
    ws.cell(check_row, 18, f'=COUNTIF(R{first_data}:R{last},"Accept")')

    ws.freeze_panes = "C4"
    ws.auto_filter.ref = f"A3:X{last}"
    ws.sheet_view.zoomScale = 90


def write_controls(ws) -> None:
    apply_page(ws, "Control Evaluation", landscape=True)
    widths(ws, {1: 12, 2: 12, 3: 42, 4: 18, 5: 14, 6: 36, 7: 40, 8: 32, 9: 36})
    banner(ws, 1, 9)
    ws.merge_cells("A2:I2")
    ws["A2"] = (
        "Control evaluation — do the existing controls work? Design and operating effectiveness are judged "
        "separately. Evidence references are fictional. CE uses the 0–4 scale on the Rubric sheet."
    )
    ws["A2"].font = font_small
    ws["A2"].alignment = wrap
    ws.row_dimensions[2].height = 24
    headers = [
        "Control ID",
        "Risk ID",
        "Control",
        "Type",
        "CE score / label",
        "Design notes",
        "Operating effectiveness",
        "Example evidence (fictional)",
        "Gap",
    ]
    header_row(ws, 3, headers)
    r = 4
    for i, c in enumerate(CONTROLS):
        zebra = i % 2 == 1
        vals = [
            c["id"],
            c["risk_id"],
            c["name"],
            c["type"],
            ce_label(c["ce"]),
            c["design"],
            c["operating"],
            c["evidence"],
            c["gap"],
        ]
        for col, val in enumerate(vals, 1):
            style_body(ws.cell(r, col, val), zebra=zebra, center=(col in {1, 2, 5}))
        ce = c["ce"]
        if ce <= 1:
            ws.cell(r, 5).fill = fill(CRIT_BG)
            ws.cell(r, 5).font = rating_font("Critical")
        elif ce == 2:
            ws.cell(r, 5).fill = fill(MED_BG)
            ws.cell(r, 5).font = rating_font("Medium")
        else:
            ws.cell(r, 5).fill = fill(LOW_BG)
            ws.cell(r, 5).font = rating_font("Low")
        ws.row_dimensions[r].height = 64
        r += 1
    last = r - 1
    set_filter(ws, 3, last, 9)
    ws.freeze_panes = "A4"


def write_acceptance(ws) -> None:
    apply_page(ws, "Acceptance Record", landscape=False)
    ws.freeze_panes = "A1"
    widths(ws, {1: 32, 2: 88})
    banner(ws, 1, 2)
    ws.merge_cells("A3:B3")
    ws["A3"] = "Formal residual-risk acceptance record (example sign-off)"
    ws["A3"].font = font_title
    ws.row_dimensions[3].height = 26
    ws.merge_cells("A4:B4")
    ws["A4"] = "One risk in this assessment is formally accepted. Names, titles, and dates are fictional and show the control, not a real approval."
    ws["A4"].font = Font(name="Calibri", size=10, italic=True, color=BANNER_FG)
    ws["A4"].fill = fill(BANNER_BG)

    fields = [
        ("Risk ID", ACCEPTANCE["risk_id"]),
        ("Risk title", ACCEPTANCE["title"]),
        ("Residual score / rating", f'{ACCEPTANCE["residual_score"]} — {ACCEPTANCE["residual_rating"]}'),
        ("Business owner (example)", ACCEPTANCE["requestor"]),
        ("Risk owner (example)", ACCEPTANCE["risk_owner"]),
        ("Approver (example)", ACCEPTANCE["approver"]),
        ("Acceptance date", ACCEPTANCE["acceptance_date"]),
        ("Review date (required)", ACCEPTANCE["review_date"]),
        ("Expiry rule", ACCEPTANCE["expiry_rule"]),
        ("Rationale", ACCEPTANCE["rationale"]),
        ("Sign-off statement", ACCEPTANCE["signoff_statement"]),
    ]
    r = 6
    for label, value in fields:
        ws.cell(r, 1, label).font = Font(name="Calibri", size=10, bold=True, color=WHITE)
        ws.cell(r, 1).fill = fill(NAVY)
        ws.cell(r, 1).alignment = wrap
        ws.cell(r, 1).border = thin
        ws.cell(r, 2, value).font = font_body
        ws.cell(r, 2).alignment = wrap
        ws.cell(r, 2).border = thin
        if "date" in label.lower() or label.startswith("Review"):
            ws.cell(r, 2).fill = fill(ACCEPT_BG)
            ws.cell(r, 2).font = Font(name="Calibri", size=10, bold=True, color="075985")
        height = 20
        if label in {"Expiry rule", "Rationale", "Sign-off statement"}:
            height = 72
        ws.row_dimensions[r].height = height
        r += 1

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 1, "Compensating controls (example)").font = font_section
    r += 1
    header_row(ws, r, ["#", "Compensating control and owner"])
    start = r
    r += 1
    for i, item in enumerate(ACCEPTANCE["compensating"], 1):
        style_body(ws.cell(r, 1, i), center=True, zebra=i % 2 == 0)
        style_body(ws.cell(r, 2, item), zebra=i % 2 == 0)
        ws.row_dimensions[r].height = 24
        r += 1
    set_filter(ws, start, r - 1, 2)

    r += 1
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 1, "Conditions of acceptance (example)").font = font_section
    r += 1
    header_row(ws, r, ["#", "Condition"])
    start = r
    r += 1
    for i, item in enumerate(ACCEPTANCE["conditions"], 1):
        style_body(ws.cell(r, 1, i), center=True, zebra=i % 2 == 0)
        style_body(ws.cell(r, 2, item), zebra=i % 2 == 0)
        ws.row_dimensions[r].height = 28
        r += 1

    r += 2
    ws.merge_cells(start_row=r, start_column=1, end_row=r, end_column=2)
    ws.cell(r, 1, "Example sign-off block (not a real approval)").font = font_section
    r += 1
    headers = ["Role (example)", "Name (example)  |  Date  |  Decision"]
    # use two-col signoff table
    style_body(ws.cell(r, 1, "Role (example)"))
    style_body(ws.cell(r, 2, "Name (example) | Date | Decision"))
    ws.cell(r, 1).font = font_header
    ws.cell(r, 2).font = font_header
    ws.cell(r, 1).fill = fill(HEADER_BG)
    ws.cell(r, 2).fill = fill(HEADER_BG)
    r += 1
    signoffs = [
        ("Business owner", f'{ACCEPTANCE["requestor"]}  |  {ACCEPTANCE["acceptance_date"]}  |  Requests acceptance; accountable for compensating controls in product scope.'),
        ("Risk owner", f'{ACCEPTANCE["risk_owner"]}  |  {ACCEPTANCE["acceptance_date"]}  |  Confirms vendor-risk compensating controls and review cycle.'),
        ("CISO (approver)", f'{ACCEPTANCE["approver"]}  |  {ACCEPTANCE["acceptance_date"]}  |  Accepts residual High (12) until {ACCEPTANCE["review_date"]}, subject to the conditions above.'),
    ]
    for i, (role, detail) in enumerate(signoffs):
        style_body(ws.cell(r, 1, role), zebra=i % 2 == 1)
        style_body(ws.cell(r, 2, detail), zebra=i % 2 == 1)
        ws.row_dimensions[r].height = 36
        r += 1


def write_dashboard(ws) -> None:
    apply_page(ws, "Dashboard", landscape=True)
    ws.freeze_panes = "A3"
    widths(ws, {1: 16, 2: 18, 3: 16, 4: 16, 5: 16, 6: 16, 7: 16, 8: 16, 9: 22, 10: 48, 11: 28, 12: 22, 13: 24})
    banner(ws, 1, 13)
    ws.merge_cells("A2:M2")
    ws["A2"] = (
        "Dashboard — example program view. Rating and treatment counts are Excel formulas against the Risk Register. "
        "They will change if you edit likelihood, impact, or treatment on that sheet. All numbers are fictional."
    )
    ws["A2"].font = font_small
    ws["A2"].alignment = wrap

    # Summary counts from register: data is rows 4-13, residual rating col Q, treatment col R, residual score col P
    # Inherent rating L, inherent score K
    ws["A3"] = "Residual rating counts (formulas)"
    ws["A3"].font = font_section
    ws.merge_cells("A3:B3")

    labels = [("Critical", "Critical"), ("High", "High"), ("Medium", "Medium"), ("Low", "Low"), ("Total", None)]
    header_row(ws, 4, ["Residual rating", "Count"])
    # only first two cols are the header visually; clear the rest of header_row's 2-col
    # header_row already painted only 2 headers if we pass 2
    ws["A5"] = "Critical"
    ws["B5"] = '=COUNTIF(\'Risk Register\'!Q4:Q13,"Critical")'
    ws["A6"] = "High"
    ws["B6"] = '=COUNTIF(\'Risk Register\'!Q4:Q13,"High")'
    ws["A7"] = "Medium"
    ws["B7"] = '=COUNTIF(\'Risk Register\'!Q4:Q13,"Medium")'
    ws["A8"] = "Low"
    ws["B8"] = '=COUNTIF(\'Risk Register\'!Q4:Q13,"Low")'
    ws["A9"] = "Total"
    ws["B9"] = "=SUM(B5:B8)"
    for r, lab in enumerate(["Critical", "High", "Medium", "Low", "Total"], 5):
        style_body(ws.cell(r, 1, lab), center=True)
        style_body(ws.cell(r, 2), center=True)
        ws.cell(r, 2).number_format = "0"
        if lab != "Total":
            ws.cell(r, 1).fill = rating_fill(lab)
            ws.cell(r, 1).font = rating_font(lab)
        else:
            ws.cell(r, 1).font = Font(name="Calibri", size=10, bold=True, color=WHITE)
            ws.cell(r, 1).fill = fill(NAVY)
            ws.cell(r, 2).font = Font(name="Calibri", size=10, bold=True)
            ws.cell(r, 2).fill = fill(ZEBRA)

    ws["D3"] = "Treatment counts (formulas)"
    ws["D3"].font = font_section
    ws.merge_cells("D3:E3")
    header_row_cells = ["Treatment", "Count"]
    for col, text in enumerate(header_row_cells, 4):
        c = ws.cell(4, col, text)
        c.font = font_header
        c.fill = fill(HEADER_BG)
        c.alignment = wrap_center
        c.border = thin
    treatments = ["Mitigate", "Accept", "Transfer", "Avoid"]
    for i, t in enumerate(treatments):
        r = 5 + i
        style_body(ws.cell(r, 4, t), center=True)
        style_body(ws.cell(r, 5, f"=COUNTIF('Risk Register'!R4:R13,\"{t}\")"), center=True)
        ws.cell(r, 5).number_format = "0"
        if t == "Accept":
            ws.cell(r, 4).fill = fill(ACCEPT_BG)
        elif t == "Mitigate":
            ws.cell(r, 4).fill = fill(MITIGATE_BG)
    style_body(ws.cell(9, 4, "Total"), center=True)
    style_body(ws.cell(9, 5, "=SUM(E5:E8)"), center=True)
    ws.cell(9, 4).font = Font(name="Calibri", size=10, bold=True, color=WHITE)
    ws.cell(9, 4).fill = fill(NAVY)
    ws.cell(9, 5).font = Font(name="Calibri", size=10, bold=True)

    ws["G3"] = "Other status checks (formulas)"
    ws["G3"].font = font_section
    ws.merge_cells("G3:H3")
    for col, text in enumerate(["Check", "Value"], 7):
        c = ws.cell(4, col, text)
        c.font = font_header
        c.fill = fill(HEADER_BG)
        c.alignment = wrap_center
        c.border = thin
    checks = [
        ("Open High not accepted", '=COUNTIFS(\'Risk Register\'!Q4:Q13,"High",\'Risk Register\'!R4:R13,"<>Accept")'),
        ("Formally accepted", '=COUNTIF(\'Risk Register\'!R4:R13,"Accept")'),
        ("Named owners", '=COUNTA(\'Risk Register\'!T4:T13)'),
        ("Avg residual score", "=AVERAGE('Risk Register'!P4:P13)"),
        ("Max residual score", "=MAX('Risk Register'!P4:P13)"),
    ]
    for i, (lab, formula) in enumerate(checks):
        r = 5 + i
        style_body(ws.cell(r, 7, lab))
        style_body(ws.cell(r, 8, formula), center=True)
        ws.cell(r, 8).number_format = "0.0" if "Avg" in lab else "0"

    # Heat map residual L (rows 5-1) x I (cols 1-5)
    ws["A11"] = "Residual risk heat map (formulas — count of register rows at each L×I cell)"
    ws["A11"].font = font_section
    ws.merge_cells("A11:F11")
    ws["A12"] = "L \\ I"
    style_body(ws.cell(12, 1, "L \\ I"), center=True)
    ws.cell(12, 1).font = font_header
    ws.cell(12, 1).fill = fill(HEADER_BG)
    for i_score in range(1, 6):
        c = ws.cell(12, i_score + 1, i_score)
        c.font = font_header
        c.fill = fill(HEADER_BG)
        c.alignment = wrap_center
        c.border = thin
        c.font = Font(name="Calibri", size=9, bold=True, color=WHITE)
    # Likelihood 5 at top to 1 at bottom
    for idx, l_score in enumerate([5, 4, 3, 2, 1]):
        r = 13 + idx
        c = ws.cell(r, 1, l_score)
        style_body(c, center=True)
        c.font = Font(name="Calibri", size=9, bold=True, color=WHITE)
        c.fill = fill(HEADER_BG)
        for i_score in range(1, 6):
            # COUNTIFS residual L col N, residual I col O
            formula = f'=COUNTIFS(\'Risk Register\'!N4:N13,{l_score},\'Risk Register\'!O4:O13,{i_score})'
            cell = ws.cell(r, i_score + 1, formula)
            style_body(cell, center=True)
            cell.number_format = "0"
            score = l_score * i_score
            cell.fill = rating_fill(rating(score))
    # Add a note under the heat map
    ws.merge_cells("A18:F18")
    ws["A18"] = "Cell color is the rating band for that L×I product (even when the count is 0). Counts are formulas."
    ws["A18"].font = font_small

    # Bar chart of residual scores — need a small data table of risk id + residual score formulas
    ws["A20"] = "Residual score by risk (formulas + chart)"
    ws["A20"].font = font_section
    ws.merge_cells("A20:B20")
    for col, text in enumerate(["Risk ID", "Residual score"], 1):
        c = ws.cell(21, col, text)
        c.font = font_header
        c.fill = fill(HEADER_BG)
        c.alignment = wrap_center
        c.border = thin
    for i in range(10):
        r = 22 + i
        src = 4 + i
        style_body(ws.cell(r, 1, f"='Risk Register'!A{src}"), center=True)
        style_body(ws.cell(r, 2, f"='Risk Register'!P{src}"), center=True)
        ws.cell(r, 2).number_format = "0"
    chart = BarChart()
    chart.type = "col"
    chart.title = "Residual scores (example data)"
    chart.y_axis.title = "Score (L×I)"
    chart.x_axis.title = None
    data = Reference(ws, min_col=2, min_row=21, max_row=31)
    cats = Reference(ws, min_col=1, min_row=22, max_row=31)
    chart.add_data(data, titles_from_data=True)
    chart.set_categories(cats)
    chart.shape = 4
    chart.style = 10
    chart.legend = None
    chart.y_axis.scaling.min = 0
    chart.y_axis.scaling.max = 25
    chart.dataLabels = DataLabelList()
    chart.dataLabels.showVal = True
    chart.height = 7
    chart.width = 15
    ws.add_chart(chart, "D20")

    # Program metrics
    ws["A34"] = "Example program metrics (defined for the fictional company — not metrics about the portfolio author)"
    ws["A34"].font = font_section
    ws.merge_cells("A34:G34")
    headers = ["Metric ID", "Metric", "Method", "Appetite / trigger (example)", "Example value as of 2026-12-06", "Owner (example)", ""]
    # Use columns A-F
    r = 35
    for col, text in enumerate(["Metric ID", "Metric", "Method", "Appetite / trigger (example)", "Example value as of 2026-12-06", "Owner (example)"], 1):
        c = ws.cell(r, col, text)
        c.font = font_header
        c.fill = fill(HEADER_BG)
        c.alignment = wrap_center
        c.border = thin
    # widen already set; metric table uses A-F
    r = 36
    for i, m in enumerate(PROGRAM_METRICS):
        vals = [m["id"], m["name"], m["method"], m["appetite"], m["example_value"], m["owner"]]
        for col, val in enumerate(vals, 1):
            style_body(ws.cell(r, col, val), zebra=i % 2 == 1)
        ws.row_dimensions[r].height = 36
        r += 1
    # Adjust a few column widths used by metrics — conflict with heat map. Leave as is; wrap will handle.
    ws.merge_cells("A43:G43")
    ws["A43"] = (
        "These KRIs are an illustration of the kind of qualitative and quantitative reporting a GRC Security Analyst "
        "would take to security and business leadership. They are calculated from example data only."
    )
    ws["A43"].font = font_small
    ws.row_dimensions[43].height = 28


def write_frameworks(ws) -> None:
    apply_page(ws, "Framework Map", landscape=True)
    widths(ws, {1: 12, 2: 28, 3: 28, 4: 28, 5: 24, 6: 24, 7: 24, 8: 22, 9: 28})
    banner(ws, 1, 9)
    ws.merge_cells("A2:I2")
    ws["A2"] = (
        "Framework and regulatory map for the ten example risks. Mappings are illustrative, aligned to the "
        "GRC Security Analyst posting's frameworks (NIST CSF, NIST RMF, ISO 27001, SOC 2, ISO 42001, GLBA, CCPA, GDPR). "
        "They are not a certified statement of applicability."
    )
    ws["A2"].font = font_small
    ws["A2"].alignment = wrap
    ws.row_dimensions[2].height = 28
    headers = [
        "Risk ID",
        "GLBA Safeguards",
        "CCPA / CPRA",
        "GDPR / UK GDPR",
        "NIST CSF 2.0",
        "NIST RMF",
        "ISO 27001:2022",
        "SOC 2 TSC",
        "ISO 42001 (AI)",
    ]
    header_row(ws, 3, headers)
    titles = {r["id"]: r["title"] for r in RISKS}
    for i, row in enumerate(FRAMEWORK_MAP):
        r = 4 + i
        vals = [
            row["risk_id"],
            row["glba"],
            row["ccpa"],
            row["gdpr"],
            row["nist_csf"],
            row["nist_rmf"],
            row["iso27001"],
            row["soc2"],
            row["iso42001"],
        ]
        for col, val in enumerate(vals, 1):
            style_body(ws.cell(r, col, val), zebra=i % 2 == 1, center=(col == 1))
        ws.cell(r, 1).font = Font(name="Calibri", size=10, bold=True, color=NAVY)
        # comment with title
        ws.row_dimensions[r].height = 72
    set_filter(ws, 3, 13, 9)
    ws.freeze_panes = "B4"
    ws.merge_cells("A15:I15")
    ws["A15"] = (
        "Hover context: "
        + " | ".join(f"{r['id']} = {r['title']}" for r in RISKS)
    )
    ws["A15"].font = font_small
    ws["A15"].alignment = wrap
    ws.row_dimensions[15].height = 48


def validate_expected() -> None:
    """Fail the build if the source data drifts from the documented expected scores."""
    assert len(RISKS) == 10, f"Expected 10 risks, got {len(RISKS)}"
    accepted = [r for r in RISKS if r["treatment"] == "Accept"]
    assert len(accepted) == 1 and accepted[0]["id"] == "RISK-02"
    expected_inh = [20, 12, 15, 15, 15, 16, 15, 12, 16, 15]
    expected_res = [10, 12, 10, 8, 8, 12, 8, 9, 12, 10]
    for risk, inh, res in zip(RISKS, expected_inh, expected_res, strict=True):
        assert inherent_score(risk) == inh, f"{risk['id']} inherent {inherent_score(risk)} != {inh}"
        assert residual_score(risk) == res, f"{risk['id']} residual {residual_score(risk)} != {res}"
        assert 1 <= risk["inh_l"] <= 5 and 1 <= risk["inh_i"] <= 5
        assert 1 <= risk["res_l"] <= 5 and 1 <= risk["res_i"] <= 5
    assert ACCEPTANCE["risk_id"] == "RISK-02"
    assert ACCEPTANCE["review_date"] == "2027-06-06"
    assert ACCEPTANCE["acceptance_date"] == "2026-12-06"


def build() -> Path:
    validate_expected()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    wb = Workbook()

    cover = wb.active
    cover.title = "Cover"
    write_cover(cover)

    rubric = wb.create_sheet("Rubric")
    write_rubric(rubric)

    assets = wb.create_sheet("Assets and Data")
    write_assets(assets)

    register = wb.create_sheet("Risk Register")
    write_register(register)

    controls = wb.create_sheet("Control Evaluation")
    write_controls(controls)

    acceptance = wb.create_sheet("Acceptance Record")
    write_acceptance(acceptance)

    dashboard = wb.create_sheet("Dashboard")
    write_dashboard(dashboard)

    frameworks = wb.create_sheet("Framework Map")
    write_frameworks(frameworks)

    # workbook properties
    wb.properties.title = "Meridian Street Valuation — Risk Assessment and Risk Register (EXAMPLE DATA)"
    wb.properties.creator = "Princeton Baker"
    wb.properties.subject = "Fictional property-valuation fintech risk assessment — Get Hired Month Project 5"
    wb.properties.description = ASSESSMENT["disclaimer"]
    wb.properties.keywords = "example data, fictional, risk register, GLBA, CCPA, GDPR, NIST CSF, ISO 27001, SOC 2, ISO 42001"

    for ws in wb.worksheets:
        ws.sheet_properties.tabColor = NAVY

    wb.save(OUTPUT)
    return OUTPUT


if __name__ == "__main__":
    path = build()
    print(f"Wrote {path}")
