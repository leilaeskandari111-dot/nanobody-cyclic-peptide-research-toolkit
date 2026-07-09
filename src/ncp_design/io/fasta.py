from pathlib import Path
def write_fasta(name, sequence, path, width=80):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path,"w",encoding="utf-8") as handle:
        handle.write(f">{name}\n")
        for i in range(0,len(sequence),width):
            handle.write(sequence[i:i+width]+"\n")
