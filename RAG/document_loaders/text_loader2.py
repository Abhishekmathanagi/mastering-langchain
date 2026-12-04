from pathlib import Path
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
from langchain_core.documents import Document

load_dotenv()

model=ChatOpenAI(model="gpt-4o-mini")
parser=StrOutputParser()
prompt=PromptTemplate(
    template="write summary of following \n{text}",
    input_variables=['text']
)

file_path=Path(__file__).parent/"sample.txt"
text=file_path.read_text(encoding="utf-8")
docs=[
    Document(
    page_content=text,
    metadata={'source':str(file_path)}
    )
]

chain=prompt|model|parser

result=chain.invoke({'text':docs[0].page_content})
print(result)