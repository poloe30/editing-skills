"""Read a UTF-8 edit map. A/B/C are source frames, not proof of visibility."""
import argparse, csv, math
from itertools import groupby
p=argparse.ArgumentParser(description=__doc__)
p.add_argument("csv_file")
p.add_argument("--at",nargs="+",type=float,default=[])
p.add_argument("--rates",nargs="+",metavar="A=60",help="Source rates for a per-angle timing review")
args=p.parse_args()
with open(args.csv_file,encoding="utf-8-sig",newline="") as f:
    table=csv.DictReader(f)
    if not {"frame","seconds","shot","A","B"}.issubset(table.fieldnames or []):
        p.error("Required columns: frame,seconds,shot,A,B")
    rows=list(table)
if not rows: p.error("No frames")
def get(r,k): return (r.get(k) or "").strip()
def angle(r): return "".join(c for c in "ABC" if get(r,c)) or "art/other"
prev=-1.
for i,r in enumerate(rows):
    try:
        t=float(r["seconds"])
        valid=(int(r["frame"])==i and 0<=t and t>prev and math.isfinite(t) and get(r,"shot"))
        for c in "ABC":
            if get(r,c):
                v=float(r[c])
                valid=valid and math.isfinite(v) and v>=0
    except (TypeError,ValueError):
        valid=False
    if not valid: p.error("Check timeline at CSV line "+str(i+2))
    prev=t
for shot,block in groupby(rows,key=lambda r:r["shot"]):
    g=list(block)
    angles=">".join(k for k,_ in groupby(g,key=angle))
    overlap=sum(bool(get(r,"A") and get(r,"B")) for r in g)
    events=[r["seconds"] for r in g if get(r,"impact")]
    print(shot,g[0]["seconds"],angles,"AB",overlap,"events",",".join(events) or "-")
for t in args.at:
    if not 0<=t<=prev: p.error("Time outside sampled frame range")
    r=min(rows,key=lambda r:abs(float(r["seconds"])-t))
    print("@",t,r["shot"],r["frame"],r["seconds"]," ".join(c+"="+get(r,c) for c in "ABC" if get(r,c)),get(r,"graphic"))
if args.rates:
    from cadence import parse_rates,report
    try:
        rates=parse_rates(args.rates)
    except (ValueError,ZeroDivisionError) as error:
        p.error(str(error))
    for channel in rates:
        if channel not in rows[0]:
            p.error("Missing channel "+channel)
    report(rows,rates)
