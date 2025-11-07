# 🤖 Build a local RAG with Ollama (Your AI BFF)

## 🎬 Watch the full tutorial on my YouTube Channel
### (Warning: May contain dad jokes and AI puns)
<div>
<a href="https://youtu.be/c5jHhMXmyo">
    <img src="thumbnail_small.png" alt="Thomas Janssen Youtube" width="200"/>
</a>
</div>

## 🎯 Prerequisites
* Python 3.11+ (Because 3.10 was too mainstream 😎)

## 🚀 Installation Guide (Don't worry, it's easier than explaining blockchain to your grandma)

### 1. Clone the repository (Like copying your friend's homework, but legal):
```
git clone https://github.com/ThomasJanssen-tech/Local-RAG-with-Ollama
cd Local-RAG-With-Ollama
```

### 2. Create a virtual environment (Your code's private blanket fort):
```
python -m venv venv
```

### 3. Activate the virtual environment (Wake up, little environment!):
```
venv\Scripts\Activate
(Mac users, you're special, use this): source venv/bin/activate
```

### 4. Install libraries (Like shopping for your code's groceries):
```
pip install -r requirements.txt
```

### 5. Add Bright Data API Key (The VIP pass to the data party 🎉)
* Get your $15 Bright Data credits: https://brdta.com/tomstechacademy
* Rename .env.example to .env (Most exciting file rename ever!)
* Add your Bright Data API key (Keep it secret, keep it safe!)
* *Want to use ChatGPT or Anthropic? Add their API keys too (Optional, but who doesn't want more AI friends?)*

## 🎮 Executing the scripts (The moment of truth!)

1. Open a terminal in VS Code (Your command center)
2. Run these magical incantations:

```
python run 1_scraping_wikipedia.py
python run 2_chunking_embedding_ingestion.py
streamlit run 3_chatbot.py
```

## 📚 Further reading (For the nerdy curious minds)
* [Vector Embedding](https://www.ibm.com/think/topics/vector-embedding) - Because regular embedding was too boring
* [Ollama Blog](https://ollama.com/blog/embedding-models) - Where llamas teach you about AI
* [LangChain Chroma](https://python.langchain.com/docs/integrations/vectorstores/chroma/) - Not the browser, the cool stuff
* [LangChain Ollama](https://python.langchain.com/docs/integrations/text_embedding/ollama/) - Where chains meet llamas
* [MxBai Embed](https://ollama.com/library/mxbai-embed-large) - The big friendly giant of embeddings
* [Qwen3](https://ollama.com/library/qwen3) - The AI that's probably smarter than your coffee machine

> "May your code be bug-free and your AI responses witty!" 🦙✨