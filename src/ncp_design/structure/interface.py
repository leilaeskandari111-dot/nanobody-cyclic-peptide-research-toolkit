from ncp_design.io.pdb import unique_residues, atoms_for_residue
from ncp_design.structure.geometry import minimum_distance
def find_interface_residues(atoms, chain_a, chain_b, cutoff=5.0):
    hits=[]
    for ca,ra,na in [r for r in unique_residues(atoms) if r[0]==chain_a]:
        aa=atoms_for_residue(atoms,ca,ra)
        for cb,rb,nb in [r for r in unique_residues(atoms) if r[0]==chain_b]:
            best=minimum_distance(aa, atoms_for_residue(atoms,cb,rb))
            if best and best[0] <= cutoff:
                d,a,b=best
                hits.append({"chain_a":ca,"residue_a":ra,"residue_name_a":na,"atom_a":a.atom_name,"chain_b":cb,"residue_b":rb,"residue_name_b":nb,"atom_b":b.atom_name,"distance":d})
    return hits
