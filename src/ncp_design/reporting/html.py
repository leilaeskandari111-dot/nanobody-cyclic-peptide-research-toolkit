from pathlib import Path
from ncp_design.io.pdb import chain_ids, unique_residues, sequence_for_chain
from ncp_design.structure.interface import find_interface_residues
from ncp_design.structure.bsa_proxy import bsa_proxy_score
from ncp_design.structure.contacts import classify_contact
def write_html_report(atoms, case, chain_a, chain_b, cutoff, out):
    hits=find_interface_residues(atoms, chain_a, chain_b, cutoff)
    bsa=bsa_proxy_score(atoms, chain_a, chain_b, cutoff)
    rows="".join(f"<tr><td>{h['chain_a']}:{h['residue_name_a']}{h['residue_a']}</td><td>{h['chain_b']}:{h['residue_name_b']}{h['residue_b']}</td><td>{h['distance']:.2f} Å</td><td>{classify_contact(h['residue_name_a'], h['residue_name_b'], h['distance'])}</td></tr>" for h in hits)
    html=f'''<!doctype html><html><head><meta charset="utf-8"><title>{case} Report</title><style>body{{font-family:Arial;margin:40px;line-height:1.5}}table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ddd;padding:8px}}th{{background:#f2f2f2}}</style></head><body><h1>{case}: Nanobody-Derived Cyclic Peptide Design Report</h1><h2>Structure summary</h2><ul><li>Chains: {", ".join(chain_ids(atoms))}</li><li>Total residues: {len(unique_residues(atoms))}</li><li>Chain {chain_a} length: {len(sequence_for_chain(atoms, chain_a))}</li><li>Chain {chain_b} length: {len(sequence_for_chain(atoms, chain_b))}</li></ul><h2>Interface analysis</h2><p>Cutoff: {cutoff} Å</p><p>BSA proxy score: {bsa["bsa_proxy_score"]}</p><p><em>Proxy only; use validated tools for real BSA.</em></p><table><tr><th>Nanobody/CDR residue</th><th>Target residue</th><th>Minimum distance</th><th>Predicted contact type</th></tr>{rows}</table></body></html>'''
    Path(out).parent.mkdir(parents=True, exist_ok=True); Path(out).write_text(html, encoding="utf-8"); return out
