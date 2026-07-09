import re
from pathlib import Path
PATTERN=re.compile(r"^\s*(\d+)\s+(-?\d+\.\d+)\s+(\d+\.\d+)\s+(\d+\.\d+)")
def parse_vina_output(path):
    rows=[]
    with open(path, encoding="utf-8", errors="ignore") as h:
        for line in h:
            m=PATTERN.match(line)
            if m: rows.append({"mode":int(m.group(1)),"affinity":float(m.group(2)),"rmsd_lb":float(m.group(3)),"rmsd_ub":float(m.group(4))})
    return rows
def summarize_vina(rows):
    if not rows: return None
    best=min(rows, key=lambda r:r["affinity"])
    return {"poses":len(rows),"best_mode":best["mode"],"best_affinity":best["affinity"],"mean_affinity":sum(r["affinity"] for r in rows)/len(rows)}
