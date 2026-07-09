from ncp_design.io.pdb import sequence_for_chain
def detect_cdr3_by_numbering(atoms, chain, start, end): return [a for a in atoms if a.chain_id==chain and start <= a.residue_id <= end]
def cdr_sequence(atoms, chain, start, end): return sequence_for_chain(detect_cdr3_by_numbering(atoms, chain, start, end), chain)
