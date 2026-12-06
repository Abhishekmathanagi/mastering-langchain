
import os
from dotenv import load_dotenv

from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate

# Load environment variables
load_dotenv()

# Identify your application to websites
os.environ["USER_AGENT"] = "MyLangChainLearningProject/1.0"

# Initialize model
model = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

# Create prompt
prompt = PromptTemplate(
    template="""
    Answer the following question using only the provided text.

    If the answer is not available, say "Information not found".

    Question: {question}

    Text:
    {text}
    """,
    input_variables=["question", "text"]
)

# Website URL
url = "https://www.amazon.in/Apple-2026-MacBook-Laptop-chip/dp/B0GR64G4H6/"

# Load website
loader = WebBaseLoader(url)
docs = loader.load()
chain = prompt | model | parser

response = chain.invoke({
    "question": "what is the product we r talking about?",
     "text": docs[0].page_content
})

print("\nAnswer:", response)