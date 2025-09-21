import os
from dotenv import load_dotenv
from pinecone import Pinecone 
import re 

load_dotenv()

def split_markdown_by_h1(md_text):
    """Converts Markdown file into a list of text chunks.
    Each chunk spans one section of the text, defined by H1s"""
    pattern = r"(?m)^# .+?(?=^# |\Z)" # from an H1 to the next H1 or EOF
    chunks = re.findall(pattern, md_text, re.DOTALL)
    return [chunk.strip() for chunk in chunks if chunk.strip()]

with open("/Users/josegarcia/developer/second-brain/gratitude.md", "r", encoding="utf-8") as f:
    content = f.read()

    chunks = split_markdown_by_h1(content)

    records = []
    for i, chunk in enumerate(chunks):
        # This is a service only allows 96 records to be inserted per request
        if (i >= 289 and i < 384): 
            records.append({
                "id": f"chunk-{i}",
                "chunk_text": chunk,
                "section": "resource"
            })

pc = Pinecone(api_key=os.getenv("PINECONE_API_KEY"))
dense_index = pc.Index("personal-historian-app")

dense_index.upsert_records("resource", records)
