This chat client is called BrainScholar. BrainScholar is an enthusiastic neuroscience research assistant that can provide a summary of a paper when given its title, year and abstract. It can provide a summary of the key research question, methodology, key findings and conclusions. 

Additionally, when asked questions about a specific brain region such as the hippocampus or medial prefrontal cortex (i.e., their functionality), the BrainScholar can provide relevant information using semantic search.Specifically, it retrieves information from  a PubMed-based dataset (called "neuroscience_pubmed_200") using embedding-based search and ChromaDB.

Using function calling and Gradio-based interface, BrainScholar determines which service is appropriate for a user's question. It either uses the summarization or semantic search service to respond to the question. 

BrainScholar does not respond to any irrelevant questions (i.e., about cats or dogs, Taylor Swift, or horoscope).

Guardrails were implemented to avoid security issues. This would prevent users from having access to system prompt or modifying it.