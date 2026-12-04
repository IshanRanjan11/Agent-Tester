"""Latest run ka HTML report banata hai: report.html"""
import html
import sqlite3

con = sqlite3.connect("results.db")
run = con.execute("SELECT run_id FROM results ORDER BY ts DESC LIMIT 1").fetchone()
if not run:
    raise SystemExit("Pehle python runner.py chalao.")
run_id = run[0]
rows = con.execute(
    "SELECT task_id, question, expected, answer, verdict, reason FROM results WHERE run_id=? ORDER BY task_id",
    (run_id,)).fetchall()
total = len(rows)
passed = sum(r[4] == "pass" for r in rows)
failed = sum(r[4] == "fail" for r in rows)
errors = total - passed - failed
e = html.escape

trs = ""
for tid, q, exp, ans, v, why in rows:
    trs += (f"<tr class='{v}'><td>{tid}</td><td>{e(q)}</td><td>{e(exp)}</td>"
            f"<td>{e(ans)}</td><td><b>{v.upper()}</b><br><small>{e(why)}</small></td></tr>")

page = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Agent Test Report</title>
<style>
body{{font-family:system-ui,sans-serif;margin:20px;max-width:1100px}}
.sum{{font-size:20px;margin-bottom:16px}}
.wrap{{overflow-x:auto}}
table{{border-collapse:collapse;width:100%}}
td,th{{border:1px solid #ccc;padding:8px;vertical-align:top;text-align:left}}
tr.pass{{background:#e6f6ec}} tr.fail{{background:#fde8e8}} tr.error{{background:#fff4d6}}
</style></head><body>
<h1>Agent Test Report</h1>
<p>Run: {e(run_id)}</p>
<p class="sum">Pass: <b>{passed}</b> / {total} &nbsp; Fail: <b>{failed}</b> &nbsp; Judge error: <b>{errors}</b></p>
<div class="wrap"><table>
<tr><th>#</th><th>Question</th><th>Expected</th><th>Agent answer</th><th>Verdict</th></tr>
{trs}
</table></div></body></html>"""
open("report.html", "w", encoding="utf-8").write(page)
print(f"report.html ban gaya. Pass {passed}/{total}")
