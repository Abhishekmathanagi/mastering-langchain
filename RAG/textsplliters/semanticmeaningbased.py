from langchain_experimental.text_splitter import SemanticChunker
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

# Initialize embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

# Initialize semantic splitter
splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=95
)

text = """
Python is a popular programming language.
It is widely used in artificial intelligence.

Machine learning allows computers to learn from data.
Deep learning uses neural networks.

Cricket is a popular sport in India.
Many people enjoy watching cricket.
"""

# Split document
chunks = splitter.create_documents([text])

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i + 1}:")
    print(chunk.page_content)