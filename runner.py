"""Sab tasks agent par chalata hai, judge se check karwata hai, aur results SQLite me save karta hai.
Chalao:  python runner.py"""
import json
import sqlite3
import time
from agent import answer
from judge import judge

DB = "results.db"


def main():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS results (
        run_id TEXT, task_id INTEGER, question TEXT, expected TEXT,
        answer TEXT, verdict TEXT, reason TEXT, ts TEXT)""")
    run_id = time.strftime("%Y%m%d-%H%M%S")
    tasks = json.load(open("tasks.json", encoding="utf-8"))
    for t in tasks:
        ans = answer(t["question"])
        j = judge(t["question"], t["expected"], ans)
        con.execute("INSERT INTO results VALUES (?,?,?,?,?,?,?,?)",
                    (run_id, t["id"], t["question"], t["expected"], ans,
                     j["verdict"], j["reason"], time.strftime("%Y-%m-%d %H:%M:%S")))
        print(f"Task {t['id']:>2}: {j['verdict']}")
    con.commit()
    con.close()
    print("Done. Ab chalao: python report.py")


if __name__ == "__main__":
    main()
