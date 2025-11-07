#################################################################################################################################################################
###############################   1.  IMPORTING MODULES AND INITIALIZING VARIABLES   ############################################################################
#################################################################################################################################################################
 
from dotenv import load_dotenv
import os
import requests
import json
import pandas as pd
import glob
 
pd.options.mode.chained_assignment = None
load_dotenv()
 
###############################   HEADERS (TAVILY)   ###########################################################################################################
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
if not TAVILY_API_KEY:
    raise RuntimeError("TAVILY_API_KEY is not set in .env")
 
headers = {
    "Content-Type": "application/json",
    "Authorization": "Bearer " + TAVILY_API_KEY,
}
 
SNAPSHOT_STORAGE_FILE = os.getenv("SNAPSHOT_STORAGE_FILE", "./tavily_cache.json")
DATASET_STORAGE_FOLDER = os.getenv("DATASET_STORAGE_FOLDER", "./datasets/")
 
keywords = pd.read_excel("keywords.xlsx")  # must include columns: Keyword, Pages
 
#################################################################################################################################################################
###############################   HELPERS   #####################################################################################################################
#################################################################################################################################################################
 
def is_valid_json_file(path: str) -> bool:
    if not os.path.isfile(path):
        return False
    try:
        if os.path.getsize(path) == 0:
            return False
        with open(path, "r", encoding="utf-8") as f:
            json.load(f)
        return True
    except Exception:
        return False
 
def fetch_tavily_results(query: str, max_results: int = 5) -> dict:
    payload = {
        "query": query,
        "max_results": int(max_results),  # Tavily expects max_results
        # You can add optional params if you want:
        # "search_depth": "advanced",
        # "include_answer": True,
        # "include_images": False,
    }
    r = requests.post("https://api.tavily.com/search", headers=headers, json=payload)
    r.raise_for_status()
    return r.json()
 
def run_all_searches_from_excel(df: pd.DataFrame) -> list:
    results = []
    for ind in df.index:
        q = str(df.loc[ind, "Keyword"])
        pages = int(df.loc[ind, "Pages"]) if not pd.isna(df.loc[ind, "Pages"]) else 1
        # Treat "Pages" as how many results to ask for:
        res = fetch_tavily_results(q, max_results=pages)
        results.append({"query": q, "max_results": pages, "result": res})
    return results
 
def save_json(path: str, data) -> None:
    folder = os.path.dirname(path)
    if folder and not os.path.exists(folder):
        os.makedirs(folder)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
 
#################################################################################################################################################################
###############################   2.  LOAD OR BUILD CACHE (REPLACES BRIGHTDATA SNAPSHOT LOGIC)   ################################################################
#################################################################################################################################################################
 
if not is_valid_json_file(SNAPSHOT_STORAGE_FILE):
    print("== > Tavily cache is missing/invalid, running searches and creating a fresh cache...")
    tavily_data = run_all_searches_from_excel(keywords)
    save_json(SNAPSHOT_STORAGE_FILE, tavily_data)
else:
    print("== > Tavily data already exists, loading from file...")
    with open(SNAPSHOT_STORAGE_FILE, "r", encoding="utf-8") as f:
        tavily_data = json.load(f)
 
#################################################################################################################################################################
###############################   3.  WRITE/EXPORT RESULTS   ####################################################################################################
#################################################################################################################################################################
 
# Clean dataset folder like your old script did
if not os.path.exists(DATASET_STORAGE_FOLDER):
    os.makedirs(DATASET_STORAGE_FOLDER)
else:
    # optional: clear previous files
    files = glob.glob(os.path.join(DATASET_STORAGE_FOLDER, "*"))
    for f in files:
        try:
            os.remove(f)
        except Exception:
            pass
 
# Save consolidated JSON
output_json = os.path.join(DATASET_STORAGE_FOLDER, "data.json")
save_json(output_json, tavily_data)
print("== > Tavily data saved to:", output_json)