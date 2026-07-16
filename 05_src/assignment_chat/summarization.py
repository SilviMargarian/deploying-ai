import sys
import os
from pathlib import Path
from dotenv import load_dotenv


SRC_DIR = Path(__file__).resolve().parent.parent

sys.path.append(str(SRC_DIR))


load_dotenv(SRC_DIR / ".env")
load_dotenv(SRC_DIR / ".secrets")


from utils.clients import get_client

client = get_client()

def summarize_paper(article_title, article_year, abstract):

    prompt = f"""
You need to provide a summary of a primary research article that a user asks.

User wants a summary of the following paper.

Title:
{article_title}

Year:
{article_year}

Abstract:
{abstract}

Provide:
1. The main research question (1 sentence).
2. Short summary of the methods (2-3 sentences).
3. Short summary of the results (2-3 sentences).
4. Conclusions (1-2 sentences).

If you don't know this paper, just say so clearly.
Do not hallucinate or make up any information.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You provide concise summaries of primary research articles."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    return response.choices[0].message.content