from ncp_design.structure.interface import find_interface_residues
def bsa_proxy_score(atoms, chain_a, chain_b, cutoff=5.0):
    hits=find_interface_residues(atoms, chain_a, chain_b, cutoff)
    ra={(h["chain_a"],h["residue_a"],h["residue_name_a"]) for h in hits}
    rb={(h["chain_b"],h["residue_b"],h["residue_name_b"]) for h in hits}
    return {"contact_pairs":len(hits),"interface_residues_chain_a":len(ra),"interface_residues_chain_b":len(rb),"bsa_proxy_score":len(hits)+len(ra)+len(rb),"note":"Proxy only; use PISA, FreeSASA, or ChimeraX for real BSA."}
