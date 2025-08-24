# tools/pubchem_tool.py
import requests
from langchain.tools import Tool

class PubChemTools:
    """Tools for retrieving molecule data from the PubChem database."""

    BASE_URL = "https://pubchem.ncbi.nlm.nih.gov/rest/pug"

    def get_molecule_info(self, cid: str) -> str:
        """
        Retrieve molecule information from PubChem by CID (Compound ID).
        Example CID: "2244" (Aspirin).
        """
        print(f"\n[TOOL] Retrieving PubChem data for CID: '{cid}'")
        url = f"{self.BASE_URL}/compound/cid/{cid}/property/MolecularFormula,MolecularWeight,CanonicalSMILES,IUPACName/JSON"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            props = data.get("PropertyTable", {}).get("Properties", [{}])[0]
            return (
                f"PubChem Data for CID {cid}:\n"
                f"- IUPAC Name: {props.get('IUPACName', 'N/A')}\n"
                f"- Molecular Formula: {props.get('MolecularFormula', 'N/A')}\n"
                f"- Molecular Weight: {props.get('MolecularWeight', 'N/A')}\n"
                f"- Canonical SMILES: {props.get('CanonicalSMILES', 'N/A')}"
            )
        return f"Could not retrieve data for CID {cid}."

    def search_molecule_by_name(self, name: str) -> str:
        """
        Search PubChem for a molecule by its common name.
        Example: "aspirin"
        """
        print(f"\n[TOOL] Searching PubChem for molecule: '{name}'")
        url = f"{self.BASE_URL}/compound/name/{name}/cids/JSON"
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            cids = data.get("IdentifierList", {}).get("CID", [])
            if cids:
                return f"Found PubChem CIDs for '{name}': {', '.join(map(str, cids))}"
            return f"No results found for '{name}'."
        return f"Error searching PubChem for '{name}'."

    def get_tools(self):
        return [
            Tool(
                name="get_pubchem_molecule_info",
                func=self.get_molecule_info,
                description="Retrieve detailed molecule info from PubChem by CID."
            ),
            Tool(
                name="search_pubchem_by_name",
                func=self.search_molecule_by_name,
                description="Search PubChem for molecule CIDs using a common name."
            )
        ]
