load examples/4U3X/original/4U3X_for_PISA.pdb
hide everything
show cartoon, chain A or chain B
color marine, chain A
color orange, chain B
select interface, (chain A within 5 of chain B) or (chain B within 5 of chain A)
show sticks, interface
zoom chain A or chain B
png interface_view.png, dpi=300
