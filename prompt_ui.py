from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import streamlit as st
from langchain_core.prompts import PromptTemplate

load_dotenv()
model = ChatOpenAI(model='gpt-4o-mini', temperature=0)

st.header('Research Tool')

if "history" not in st.session_state:
    st.session_state.history = []

paper = st.selectbox(
    "Choose research paper",
    ["Attention Is All You Need", "BERT", "GPT-3", "ResNet", "Other (type below)"]
)

style = st.selectbox(
    "Summary style",
    ["Simple (ELI5)", "Detailed (technical)", "Bullet points", "Abstract-style"]
)

output_format = st.selectbox(
    "Output format",
    ["Plain summary", "Key takeaways + limitations", "Q&A format"]
)

user_input = st.text_input("Enter your question about the paper")

template = PromptTemplate(
    template="""You are a research assistant helping a user understand academic papers.

Paper: {paper}
Desired explanation style: {style}
Desired output format: {output_format}

User's request: {query}

Instructions:
- Tailor the depth and vocabulary strictly to the "{style}" style.
- Structure the response according to the "{output_format}" format.
- If the style is "Simple (ELI5)", avoid jargon and use analogies.
- If the style is "Detailed (technical)", include methodology, architecture, and results.
- If the format is "Key takeaways + limitations", end with a short limitations section.
- If the format is "Q&A format", present the answer as question-answer pairs.
- Keep the response focused only on the specified paper; do not mix in unrelated papers.
""",
    input_variables=['paper', 'style', 'output_format', 'query'],
    validate_template=True
)

if st.button('Summarize'):
    if user_input:
        final_prompt = template.invoke({
            'paper': paper,
            'style': style,
            'output_format': output_format,
            'query': user_input
        })
        result = model.invoke(final_prompt)
        st.session_state.history.append((user_input, result.content))

for question, answer in reversed(st.session_state.history):
    st.markdown(f"**You:** {question}")
    st.markdown(f"**Bot:** {answer}")
    st.markdown("---")