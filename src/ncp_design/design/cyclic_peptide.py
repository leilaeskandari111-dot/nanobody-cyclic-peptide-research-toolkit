def make_cyclic_candidate(sequence, linker="GG"): return sequence.replace(" ","").replace("\n","").upper()+linker.upper()
def candidate_summary(sequence, linker="GG"):
    c=make_cyclic_candidate(sequence, linker)
    return {"core_sequence":sequence.upper(),"linker":linker.upper(),"candidate_linear_representation":c,"length":len(c)}
