tests = {
    "streamlit": "streamlit",
    "pypdf": "pypdf",
    "pandas": "pandas",
    "numpy": "numpy",
    "faiss": "faiss",
    "ollama": "ollama",
    "plotly": "plotly",
    "sklearn": "sklearn",
    "dotenv": "dotenv",
    "rank_bm25": "rank_bm25"
}

for name, module in tests.items():
    try:
        __import__(module)
        print(f"✅ {name} installed")
    except ImportError as e:
        print(f"❌ {name} NOT installed")
        print(e)