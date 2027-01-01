---
name: word-report
description: Builds a Word document (.docx) report from frac.fyi results, with a title, summary, charts, tables and notes in the frac.fyi style. Use when the user asks for a Word report, a Word document, a .docx, or a report they can edit, print or send.
---

# Word report

Use `scripts/report.py` in this folder. It sets the fonts, colours, tables and page numbers, so reports look alike. Read the file, put its code at the top of your script, then build the document with its functions. Do not restyle it. The paths below are frac.bot's; elsewhere, use the folder your client gives for files.

```python
doc = new_report("Pad 05-18-042-03W5", "Decline review of 6 wells, data to October 2026")
summary(doc, ["The pad has made 41 e6m3 of gas.", "Two wells hold 60% of the remaining gas."])
heading(doc, "Forecast")
figure(doc, "/workspace/out/decline.png", "Gas rate and forecast for each well")
table(doc, ["Licence", "EUR (e6m3)"], [["0514937", 12.4]])
notes(doc, ["The first and last months are left out of each fit."])
doc.save("/workspace/out/pad-05-18-decline.docx")
```

## Order

1. Title and one line that says what it covers and the data date.
2. Summary: 2 to 4 sentences with the answer and the main numbers.
3. One section per finding: the finding as the heading, a chart or a table, and a short paragraph that says what it means.
4. Notes: method, what was left out, data limits.

## Rules

- Write for someone who has not seen the chat. Give units with every number.
- Use the same rounding for the same quantity everywhere. The text, tables and charts must agree.
- At most 7 columns in a table. Put longer data in a spreadsheet and refer to it.
- Every chart needs a caption, and the text must mention it.
- No empty sections, no filler, no signature or company logo unless the user gave one.

## Check before you answer

Open the saved file again with `Document(path)`. Print its headings, the number of tables and pictures, and the summary text. Compare the numbers with your printed results.
