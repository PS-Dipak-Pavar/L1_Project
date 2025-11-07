import os
from dotenv import load_dotenv
import streamlit as st

from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain.chat_models import init_chat_model
from langchain_core.messages import AIMessage, HumanMessage

load_dotenv()

# --- Initialize models and vector store ---
embeddings = OllamaEmbeddings(model=os.getenv("EMBEDDING_MODEL"))

vector_store = Chroma(
    collection_name=os.getenv("COLLECTION_NAME"),
    embedding_function=embeddings,
    persist_directory=os.getenv("DATABASE_LOCATION"),
)

llm = init_chat_model(
    os.getenv("CHAT_MODEL"),
    model_provider=os.getenv("MODEL_PROVIDER"),
    temperature=0
)

# --- Streamlit UI ---
st.set_page_config(page_title="Agentic RAG Chatbot", page_icon="🦜")
st.title("🦜 Agentic RAG Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    role = "user" if isinstance(message, HumanMessage) else "assistant"
    with st.chat_message(role):
        st.markdown(message.content)

user_question = st.chat_input("Ask me anything about your dataset...")

# --- Retrieval-Augmented Answer ---
def rag_query(query):
    retrieved_docs = vector_store.similarity_search(query, k=3)
    if not retrieved_docs:
        return "I couldn’t find relevant information in the database."

    context = "\n\n".join(
        [f"Source: {doc.metadata.get('source', 'unknown')}\n{doc.page_content}" for doc in retrieved_docs]
    )

    prompt = f"""You are a helpful assistant. Use the following context to answer the question.

Context:
{context}

Question: {query}

If you don't know the answer, say "I don't know".
Provide the source at the end.
"""
    response = llm.invoke(prompt)
    return response.content

# --- Chat Interaction ---
if user_question:
    st.session_state.messages.append(HumanMessage(user_question))

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        answer = rag_query(user_question)
        st.markdown(answer)
        st.session_state.messages.append(AIMessage(answer))
