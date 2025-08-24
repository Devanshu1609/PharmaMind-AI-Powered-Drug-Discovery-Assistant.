from tools.chembl_tool import ChEMBLTools

chembl = ChEMBLTools()

print(chembl.search_molecule_by_name("aspirin"))
# → Returns CHEMBL25 | ASPIRIN

print(chembl.search_targets_by_name("kinase"))
# → Returns CHEMBL240 | Protein Kinase C etc.
