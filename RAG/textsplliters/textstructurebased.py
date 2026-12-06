from langchain_text_splitters import RecursiveCharacterTextSplitter
text="""
making intelligent decisions. Machine learning emerged as an important branch of artificial
intelligence, allowing computers to identify patterns in large datasets and improve their
performance without requiring developers to manually program every possible situation. Deep
learning further expanded these capabilities through artificial neural networks inspired by the
structure of the human brain, enabling machines to recognize images, understand speech,
translate languages, and generate meaningful content. Natural Language Processing became
another significant development because it allowed computers to understand and interact with
human language, making applications such as virtual assistants, conversational chatbots,
automated customer support systems, and intelligent search engines possible. In recent years,
generative artificial intelligence has attracted considerable attention because it can create new
content, including text, images, audio, videos, and computer programs, based on instructions
provided by users. Large Language Models are an important part of this development because
they are trained on enormous collections of text and learn relationships between words, sentences,
and concepts. These models can summarize lengthy documents, answer questions, explain
technical subjects, assist with programming, and support creative activities. Nevertheless,
language models also have limitations because their responses may occasionally contain incorrect
information, outdated facts, or explanations that sound convincing without being accurate.
Retrieval-Augmented Generation addresses some of these limitations by connecting language
models to external knowledge sources such as documents, databases, websites, and
organizational records. A typical RAG application begins by collecting information through
document loaders, which extract content from different file formats and data sources. The
extracted content is then divided into smaller sections using text splitters so that each section can
be processed and retrieved efficiently. Embedding models convert these sections into numerical
vectors that represent their semantic meaning, and vector databases store these representations
for similarity searches. When a user submits a question, the application converts that question into
an embedding and searches the database for relevant information. The retrieved sections are
combined with the original question and supplied to a language model, which generates an answer
using the available context. Frameworks such as LangChain simplify this development process by
providing reusable components for document loading, text splitting, embeddings, vector storage,
retrieval, prompt construction, and model interaction. AI engineers use these components to build
practical applications such as intelligent document assistants, resume analysis systems, research
tools, educational chatbots, and enterprise knowledge management platforms. As artificial
intelligence continues to evolve, developers will need strong foundations in Python programming,
software engineering, data processing, APIs, machine learning, and system design. Understanding
how individual components work together is more valuable than simply memorizing framework
functions because real-world applications require developers to select appropriate tools, handle
errors, manage costs, evaluate outputs, and design reliable systems. The future of artificial
intelligence will therefore depend not only on increasingly powerful models but also on engineers
who can transform these capabilities into useful, trustworthy, and accessible applications that solve
meaningful problems."""

spliter=RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=30,
)
chunks=spliter.split_text(text)

print(len(chunks))
print(chunks[1])