# tools/pubmed_tool.py
from langchain.tools import Tool
from Bio import Entrez

class PubMedTools:
    """Tools for retrieving biomedical literature from PubMed."""
    
    def __init__(self, email: str = "your_email@example.com"):
        """
        Initialize the PubMed tool.
        NCBI requires an email for API usage.
        Replace 'your_email@example.com' with your own email.
        """
        Entrez.email = email

    def search_pubmed_abstracts(self, query: str, max_results: int = 5) -> str:
        """
        Search PubMed for abstracts on a given topic.
        Returns a formatted string of paper titles and abstracts.
        """
        print(f"\n[TOOL] Searching PubMed for '{query}' (max {max_results} results)...")
        
        try:
            # Step 1: Search PubMed for matching PMIDs
            handle = Entrez.esearch(db="pubmed", term=query, retmax=max_results)
            record = Entrez.read(handle)
            ids = record.get("IdList", [])
            handle.close()

            if not ids:
                return f"No PubMed results found for '{query}'."

            # Step 2: Fetch details (title + abstract) for each PMID
            summaries = []
            for pmid in ids:
                summary_handle = Entrez.efetch(db="pubmed", id=pmid, rettype="abstract", retmode="text")
                abstract = summary_handle.read().strip()
                summary_handle.close()
                summaries.append(f"PMID: {pmid}\n{abstract}\n{'-'*60}")

            return "\n".join(summaries)

        except Exception as e:
            return f"Error while fetching PubMed results: {str(e)}"

    def get_tools(self):
        """Return tools for LangChain agent."""
        return [
            Tool(
                name="search_pubmed_abstracts",
                func=self.search_pubmed_abstracts,
                description=(
                    "Search PubMed for biomedical literature abstracts. "
                    "Input should be a search query like 'cancer immunotherapy'. "
                    "Returns top results with abstracts."
                )
            )
        ]
