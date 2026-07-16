import sys
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(SRC_DIR))

from assignment_chat.summarization import summarize_paper
from assignment_chat.semantic_search import semantic_search

#Tool 1: summarize paper

def summarize_article(title, year, abstract):
    """
    Summarize a primary research article.

    Parameters:
        title: Title of the article.
        year: Publication year.
        abstract: Article abstract.

    Returns:
        Summary of the article.
    """

    return summarize_paper(
        article_title=title,
        article_year=year,
        abstract=abstract
    )

#Tool 2: Find neuroscience literature

def search_literature(query):
    """
    Search neuroscience literature using semantic search.

    Parameters:
        query: Question or topic to search.

    Returns:
        Relevant PubMed abstracts.
    """

    results = semantic_search(
        query,
        n_results=3
    )


    papers = []

    for title, abstract in zip(
        results["metadatas"][0],
        results["documents"][0]
    ):

        papers.append(
            {
                "title": title["title"],
                "abstract": abstract
            }
        )

    return papers

tools = [

    {
        "type": "function",
        "function": {

            "name": "summarize_article",

            "description":
                "Summarize a primary research article when the user provides a title, year, and abstract.",

            "parameters": {

                "type": "object",

                "properties": {

                    "title": {
                        "type": "string",
                        "description":
                        "Title of the research article."
                    },

                    "year": {
                        "type": "string",
                        "description":
                        "Publication year of the article."
                    },

                    "abstract": {
                        "type": "string",
                        "description":
                        "Abstract of the research article."
                    }
                },

                "required": [
                    "title",
                    "year",
                    "abstract"
                ]
            }
        }
    },


    {
        "type": "function",

        "function": {

            "name": "search_literature",

            "description":
                "Search neuroscience literature when the user asks a scientific question or needs relevant papers.",

            "parameters": {

                "type": "object",

                "properties": {

                    "query": {

                        "type": "string",

                        "description":
                        "The neuroscience question or topic to search."
                    }
                },

                "required": [
                    "query"
                ]
            }
        }
    }
]