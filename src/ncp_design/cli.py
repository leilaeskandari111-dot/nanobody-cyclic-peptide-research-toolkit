import argparse
from ncp_design.io.pdb import parse_pdb, write_pdb, chain_ids, unique_residues, sequence_for_chain, atoms_for_residue
from ncp_design.design.cdr import detect_cdr3_by_numbering, cdr_sequence
from ncp_design.structure.interface import find_interface_residues
from ncp_design.structure.geometry import minimum_distance
from ncp_design.structure.bsa_proxy import bsa_proxy_score
from ncp_design.reporting.html import write_html_report

def analyze(args):
    atoms=parse_pdb(args.pdb)
    print(f"Atoms: {len(atoms)}")
    print(f"Residues: {len(unique_residues(atoms))}")
    print(f"Chains: {', '.join(chain_ids(atoms))}")
    for c in chain_ids(atoms): print(f"Chain {c}: {len(sequence_for_chain(atoms,c))} aa")

def cdr3(args):
    atoms=parse_pdb(args.pdb)
    print(cdr_sequence(atoms,args.chain,args.start,args.end))

def extract_cdr(args):
    atoms=parse_pdb(args.pdb)
    write_pdb(detect_cdr3_by_numbering(atoms,args.chain,args.start,args.end), args.out)
    print(f"Saved {args.out}")

def interface(args):
    hits=find_interface_residues(parse_pdb(args.pdb),args.nanobody_chain,args.antigen_chain,args.cutoff)
    for h in hits: print(f"{h['chain_a']}:{h['residue_name_a']}{h['residue_a']} -- {h['chain_b']}:{h['residue_name_b']}{h['residue_b']} | {h['distance']:.2f} Å")
    print(f"Total contacts: {len(hits)}")

def bsa(args): print(bsa_proxy_score(parse_pdb(args.pdb),args.chain_a,args.chain_b,args.cutoff))

def report(args):
    write_html_report(parse_pdb(args.pdb),args.case,args.chain_a,args.chain_b,args.cutoff,args.out)
    print(f"Saved {args.out}")

def main():
    p=argparse.ArgumentParser(description="Nanobody cyclic peptide research toolkit")
    s=p.add_subparsers(required=True)
    sp=s.add_parser("analyze"); sp.add_argument("pdb"); sp.set_defaults(func=analyze)
    sp=s.add_parser("cdr3-detect"); sp.add_argument("pdb"); sp.add_argument("--chain",required=True); sp.add_argument("--start",type=int,required=True); sp.add_argument("--end",type=int,required=True); sp.set_defaults(func=cdr3)
    sp=s.add_parser("extract-cdr"); sp.add_argument("pdb"); sp.add_argument("--chain",required=True); sp.add_argument("--start",type=int,required=True); sp.add_argument("--end",type=int,required=True); sp.add_argument("--out",required=True); sp.set_defaults(func=extract_cdr)
    sp=s.add_parser("interface"); sp.add_argument("pdb"); sp.add_argument("--nanobody-chain",required=True); sp.add_argument("--antigen-chain",required=True); sp.add_argument("--cutoff",type=float,default=5); sp.set_defaults(func=interface)
    sp=s.add_parser("bsa-proxy"); sp.add_argument("pdb"); sp.add_argument("--chain-a",required=True); sp.add_argument("--chain-b",required=True); sp.add_argument("--cutoff",type=float,default=5); sp.set_defaults(func=bsa)
    sp=s.add_parser("html-report"); sp.add_argument("pdb"); sp.add_argument("--case",required=True); sp.add_argument("--chain-a",required=True); sp.add_argument("--chain-b",required=True); sp.add_argument("--cutoff",type=float,default=5); sp.add_argument("--out",required=True); sp.set_defaults(func=report)
    args=p.parse_args(); args.func(args)
if __name__=="__main__": main()
