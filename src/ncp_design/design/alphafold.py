from pathlib import Path
from ncp_design.io.fasta import write_fasta
def prepare_batch_from_csv(csv_path, out_dir):
    Path(out_dir).mkdir(parents=True, exist_ok=True); outs=[]
    with open(csv_path, encoding="utf-8") as handle:
        handle.readline()
        for line in handle:
            if line.strip():
                name,seq=line.strip().split(",",1)
                out=Path(out_dir)/f"{name}.fasta"
                write_fasta(name, seq, str(out)); outs.append(str(out))
    return outs
