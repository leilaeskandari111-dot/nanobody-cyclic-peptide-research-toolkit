from dataclasses import dataclass
from pathlib import Path
THREE_TO_ONE={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
@dataclass(frozen=True)
class Atom:
    record:str; atom_id:int; atom_name:str; residue_name:str; chain_id:str; residue_id:int; x:float; y:float; z:float; element:str; line:str
def parse_pdb(path):
    atoms=[]
    with open(path, encoding="utf-8", errors="ignore") as handle:
        for line in handle:
            if line.startswith(("ATOM","HETATM")):
                try:
                    atoms.append(Atom(line[:6].strip(), int(line[6:11]), line[12:16].strip(), line[17:20].strip(), line[21].strip() or "_", int(line[22:26]), float(line[30:38]), float(line[38:46]), float(line[46:54]), line[76:78].strip() if len(line)>=78 else "", line.rstrip("\n")))
                except ValueError:
                    pass
    return atoms
def write_pdb(atoms,path):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path,"w",encoding="utf-8") as handle:
        for atom in atoms: handle.write(atom.line+"\n")
        handle.write("END\n")
def chain_ids(atoms): return sorted({a.chain_id for a in atoms})
def unique_residues(atoms): return sorted({(a.chain_id,a.residue_id,a.residue_name) for a in atoms}, key=lambda x:(x[0],x[1]))
def atoms_for_chain(atoms, chain): return [a for a in atoms if a.chain_id==chain]
def atoms_for_residue(atoms, chain, residue): return [a for a in atoms if a.chain_id==chain and a.residue_id==residue]
def sequence_for_chain(atoms, chain): return "".join(THREE_TO_ONE.get(r,"X") for _,_,r in unique_residues(atoms_for_chain(atoms, chain)))
