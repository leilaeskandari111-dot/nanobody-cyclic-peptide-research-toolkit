load examples/1MEL/original/1MEL_CDR3_99_109_full_antigen.pdb
hide everything
show cartoon, chain A or chain L
color marine, chain A
color orange, chain L
select interface, (chain A within 5 of chain L) or (chain L within 5 of chain A)
show sticks, interface
zoom chain A or chain L
png interface_view.png, dpi=300
