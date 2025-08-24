# tools/chembl_tool.py
import requests
from langchain.tools import Tool

BASE_URL = "https://www.ebi.ac.uk/chembl/api/data"

class ChEMBLTools:
    """Tools for retrieving molecule and target data from the ChEMBL database."""

    def get_molecule_info(self, molecule_id: str) -> str:
        """
        Retrieve molecule information from ChEMBL by molecule ID.
        Example: 'CHEMBL25'
        """
        print(f"\n[TOOL] Retrieving ChEMBL data for: '{molecule_id}'")
        url = f"{BASE_URL}/molecule/{molecule_id}.json"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return str(data)
        return f"Failed to retrieve data for {molecule_id}"

    def search_molecule_by_name(self, name: str) -> str:
        """
        Search molecules in ChEMBL by common name (e.g., 'aspirin').
        """
        print(f"\n[TOOL] Searching ChEMBL molecules by name: '{name}'")
        url = f"{BASE_URL}/molecule.json?pref_name__icontains={name}&limit=3"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            results = [
                f"{m['molecule_chembl_id']} | {m.get('pref_name', 'N/A')}"
                for m in data.get("molecules", [])
            ]
            return "\n".join(results) if results else "No molecules found."
        return f"Failed to search molecules for {name}"

    def search_targets_by_name(self, target: str) -> str:
        """
        Search targets (e.g., proteins, enzymes) in ChEMBL by name.
        Example: 'kinase'
        """
        print(f"\n[TOOL] Searching ChEMBL targets by name: '{target}'")
        url = f"{BASE_URL}/target.json?pref_name__icontains={target}&limit=3"
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            results = [
                f"{t['target_chembl_id']} | {t.get('pref_name', 'N/A')}"
                for t in data.get("targets", [])
            ]
            return "\n".join(results) if results else "No targets found."
        return f"Failed to search targets for {target}"

    def get_tools(self):
        return [
            Tool(
                name="get_chembl_molecule_info",
                func=self.get_molecule_info,
                description="Retrieve detailed molecule info from ChEMBL by ID (e.g., CHEMBL25)."
            ),
            Tool(
                name="search_chembl_molecule_by_name",
                func=self.search_molecule_by_name,
                description="Search for molecules in ChEMBL by common name (e.g., 'aspirin')."
            ),
            Tool(
                name="search_chembl_targets_by_name",
                func=self.search_targets_by_name,
                description="Search for targets (proteins, enzymes) in ChEMBL by name (e.g., 'kinase')."
            )
        ]
