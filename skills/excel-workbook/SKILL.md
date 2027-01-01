---
name: excel-workbook
description: Builds an Excel workbook (.xlsx) from frac.fyi data with typed numbers, live formulas, frozen headers and units. Use when the user asks for frac.fyi data in Excel, a spreadsheet, an .xlsx or a CSV they will work with, or for the data behind an answer.
---

# Excel workbook

Build it with `openpyxl`.

## Sheets

1. `Summary`: what the workbook holds, the data date, the main results and the assumptions.
2. One sheet per dataset, with one row per record and one header row at the top.
3. `Notes`, only when there is something to say: method, exclusions, data limits.

## Rules

- Store numbers as numbers and dates as dates. Store licences and UWIs as text so leading zeros stay.
- Put the unit in the header: `Gas (e3m3/d)`. Never put it in the cell.
- Totals, averages and ratios are formulas that point at the data, so they update when the user edits it. Put assumptions such as price or economic limit in their own labelled cells and point formulas at them.
- Results that come from a Python fit stay as values. Say so on the `Summary` sheet.
- Header row: bold, frozen, with a filter. Set each column width to fit its content, up to 40.
- Number formats: `#,##0` for volumes, `#,##0.0` for rates, `yyyy-mm` for months.
- Leave missing data blank. Never write 0 for it.
- Plain white sheets. No merged cells, no coloured blocks.

## Check before you answer

Load the saved file again. Print each sheet's name and size, and look for cells that hold `#REF!`, `#DIV/0!` or `nan`. openpyxl does not calculate formulas, so check the totals you quote in Python.
