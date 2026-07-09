load examples/2I26/original/2I26_CDR3_88_93_full_antigen.pdb
hide everything
show cartoon, chain N or chain L
color marine, chain N
color orange, chain L
select interface, (chain N within 5 of chain L) or (chain L within 5 of chain N)
show sticks, interface
zoom chain N or chain L
png interface_view.png, dpi=300
