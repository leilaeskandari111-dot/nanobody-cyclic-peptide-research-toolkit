from pathlib import Path
def write_mutation_file(chain, residue, aa, out):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    with open(out,"w",encoding="utf-8") as h: h.write(f"total 1\n1\n{chain} {residue} {aa.upper()}\n")
    return out
def parse_ddg_scores(score_file):
    rows=[]
    with open(score_file, encoding="utf-8", errors="ignore") as h:
        for line in h:
            if line.lower().startswith("mutation") or not line.strip(): continue
            parts=line.split()
            if len(parts)>=2:
                try: rows.append({"mutation":parts[0],"ddg":float(parts[1])})
                except ValueError: pass
    return sorted(rows, key=lambda x:x["ddg"])
