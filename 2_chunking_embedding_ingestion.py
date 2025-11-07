#################################################################################################################################################################
###############################   IMPORTS & INITIALIZATION   ###################################################################################################
#################################################################################################################################################################

from dotenv import load_dotenv
import os
import json
import shutil
from uuid import uuid4
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

#################################################################################################################################################################
###############################   INITIALIZE EMBEDDINGS & DATABASE   ############################################################################################
#################################################################################################################################################################

embeddings = OllamaEmbeddings(
    model=os.getenv("EMBEDDING_MODEL"),
)

db_path = os.getenv("DATABASE_LOCATION")
if os.path.exists(db_path):
    shutil.rmtree(db_path)

vector_store = Chroma(
    collection_name=os.getenv("COLLECTION_NAME"),
    embedding_function=embeddings,
    persist_directory=db_path,
)

#################################################################################################################################################################
###############################   TEXT SPLITTER   ###############################################################################################################
#################################################################################################################################################################

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    length_function=len,
    is_separator_regex=False,
)

#################################################################################################################################################################
###############################   PROCESS THE TAVILY JSON STRUCTURE   ###########################################################################################
#################################################################################################################################################################

def load_tavily_json(file_path):
    """Load the Tavily data.json file and flatten all results into simple dicts."""
    with open(file_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    flattened = []
    for entry in data:
        results = entry.get("result", {}).get("results", [])
        for res in results:
            url = res.get("url", "")
            title = res.get("title", "")
            content = res.get("content", "")
            if content:
                flattened.append({
                    "url": url,
                    "title": title,
                    "raw_text": content
                })
    return flattened

#################################################################################################################################################################
###############################   MAIN INGESTION LOOP   #########################################################################################################
#################################################################################################################################################################

dataset_path = os.path.join(os.getenv("DATASET_STORAGE_FOLDER"), "data.json")
file_content = load_tavily_json(dataset_path)

print(f"Loaded {len(file_content)} documents from Tavily data.")

for doc in file_content:
    if not doc["raw_text"]:
        continue

    texts = text_splitter.create_documents(
        [doc["raw_text"]],
        metadatas=[{"source": doc["url"], "title": doc["title"]}]
    )

    uuids = [str(uuid4()) for _ in range(len(texts))]
    vector_store.add_documents(documents=texts, ids=uuids)

print("✅ Embedding and ingestion completed successfully.")
