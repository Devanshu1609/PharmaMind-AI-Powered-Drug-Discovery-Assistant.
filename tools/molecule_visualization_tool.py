# tools/molecule_visualization_tool.py
from rdkit import Chem
from rdkit.Chem import Draw
from langchain.tools import Tool

class MoleculeVisualizationTools:
    """Tool to visualize chemical structures from SMILES strings."""

    def visualize_molecule(self, smiles: str, file_name: str = "molecule.png") -> str:
        """
        Convert a SMILES string into an image (PNG) and save it locally.
        Returns the path to the saved image.
        """
        print(f"\n[TOOL] Visualizing molecule for SMILES: '{smiles}'")

        try:
            mol = Chem.MolFromSmiles(smiles)
            if mol is None:
                return "Invalid SMILES string."

            # Draw molecule and save as PNG
            Draw.MolToFile(mol, file_name, size=(400, 400))
            return f"Molecule image saved as '{file_name}'"
        except Exception as e:
            return f"Error generating molecule image: {e}"

    def get_tools(self):
        return [
            Tool(
                name="visualize_molecule",
                func=self.visualize_molecule,
                description="Convert a SMILES string into a PNG image of the chemical structure."
            )
        ]
