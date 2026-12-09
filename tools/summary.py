"""挑完 24 小时又涨了几倍：按哪一档、发出多久、作者粉丝分开看。只用 Python 标准库。

  python3 tools/summary.py
"""
import csv
import statistics
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def read(name):
    with open(DATA / f"{name}.csv", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


picks = {(p["post_id"], p["picked_at"]): p for p in read("picks")}
rows = [(picks[(c["post_id"], c["picked_at"])], float(c["growth"])) for c in read("checks")
        if c["target_hours"] == "24" and c["growth"] and (c["post_id"], c["picked_at"]) in picks]
if not rows:
    raise SystemExit("还没有挑完满 24 小时的数据")


def show(title, key):
    groups = {}
    for p, g in rows:
        groups.setdefault(key(p), []).append(g)
    print(f"\n{title}")
    for k in sorted(groups):
        v = groups[k]
        print(f"  {k:<16} {len(v):>3} 条  中位数 {statistics.median(v):>5.1f} 倍  翻倍的 {sum(x >= 2 for x in v):>3} 条")


def age(p):
    h = float(p["age_hours"] or 0)
    return "发出不到 3 小时" if h < 3 else "3 到 12 小时" if h < 12 else "12 小时以上"


def fans(p):
    n = int(float(p["followers"] or 0))
    return "粉丝不到 1 万" if n < 10000 else "1 万到 10 万" if n < 100000 else "10 万以上"


gs = [g for _, g in rows]
print(f"一共 {len(rows)} 条，挑完 24 小时浏览中位数是挑的时候的 {statistics.median(gs):.1f} 倍，{sum(g >= 2 for g in gs)} 条翻倍")
show("按哪一档", lambda p: f"{p['kind']} {p['time'][:2]}点")
show("按挑的时候发出多久", age)
show("按作者粉丝", fans)
