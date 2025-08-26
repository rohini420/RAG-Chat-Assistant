import openai
import pydantic

from llama_index.readers.wikipedia import WikipediaReader
from llama_index.core.indices.vector_store import VectorStoreIndex
from llama_index.core.node_parser import SentenceSplitter
from llama_index.program.openai import OpenAIPydanticProgram

from utils import get_apikey

# Place below your existing imports in index_wikipages.py

class WikiPageList(pydantic.BaseModel):
    """A list of Wikipedia page titles to be indexed."""
    pages: list[str] = pydantic.Field(
        description="List of Wikipedia page titles extracted from the user request."
    )

def wikipage_list(user_request: str) -> list[str]:
    # Assign API key
    openai.api_key = get_apikey()

    # Prompt template
    prompt_template_str = """
You are a helpful assistant.
From the user's request, extract ONLY the Wikipedia page titles as a JSON object
matching the schema: {"pages": [<titles as strings>]}.
Do not include explanations or extra text.

User request: {request}
"""

    # Structured output program
    program = OpenAIPydanticProgram.from_defaults(
        output_cls=WikiPageList,
        prompt_template_str=prompt_template_str,
    )

    result: WikiPageList = program(request=user_request)
    return result.pages

# Add this to index_wikipages.py

def create_wikidocs(pages: list[str]):
    reader = WikipediaReader()
    docs = reader.load_data(pages=pages)
    return docs

# Add this to index_wikipages.py

def create_index(user_request: str):
    # Step 1: get page list from user request
    pages = wikipage_list(user_request)

    # Step 2: load Wikipedia documents
    docs = create_wikidocs(pages)

    # Step 3: create sentence splitter
    splitter = SentenceSplitter(chunk_size=150, chunk_overlap=45)

    # Step 4: split docs into nodes
    nodes = splitter.get_nodes_from_documents(docs)

    # Step 5: create vector index
    index = VectorStoreIndex(nodes)

    return index


