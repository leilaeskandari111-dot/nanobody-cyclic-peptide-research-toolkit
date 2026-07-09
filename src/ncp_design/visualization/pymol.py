from pathlib import Path
def write_pymol_interface_script(pdb_path, chain_a, chain_b, out):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(f'''load {pdb_path}
hide everything
show cartoon, chain {chain_a} or chain {chain_b}
color marine, chain {chain_a}
color orange, chain {chain_b}
select interface, (chain {chain_a} within 5 of chain {chain_b}) or (chain {chain_b} within 5 of chain {chain_a})
show sticks, interface
zoom chain {chain_a} or chain {chain_b}
png interface_view.png, dpi=300
''', encoding="utf-8")
    return out
