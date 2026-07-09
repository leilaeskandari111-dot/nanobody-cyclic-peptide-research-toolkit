from pathlib import Path
def write_chimerax_interface_script(pdb_path, chain_a, chain_b, out):
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    Path(out).write_text(f'''open {pdb_path}
cartoon
color /{chain_a} cornflower blue
color /{chain_b} orange
select /{chain_a} & /{chain_b} around 5
style sel stick
view
save interface_view.png width 1600 height 1200
''', encoding="utf-8")
    return out
