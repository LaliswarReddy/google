import pandas as pd
import chromadb
import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, 'historical_data.csv')
DB_PATH = os.path.join(BASE_DIR, 'chroma_db')

def get_collection():
    """Initializes and returns the ChromaDB collection."""
    client = chromadb.PersistentClient(path=DB_PATH)
    return client.get_or_create_collection(name="cl_history")

def ingest_data():
    """Reads CSV and ingests data into ChromaDB if empty."""
    collection = get_collection()
    
    if collection.count() > 0:
        print("Knowledge Base already populated.")
        return

    if not os.path.exists(DATA_PATH):
        print(f"Error: {DATA_PATH} not found.")
        return

    print("Ingesting historical data...")
    df = pd.read_csv(DATA_PATH)
    
    # Fill NA to avoid vectorization errors
    df = df.fillna("Unknown")

    documents = df['Description'].tolist()
    # Metadatas must be a list of dictionaries
    metadatas = df.drop(columns=['Description']).to_dict('records')
    # Ensure all metadata values are strings or simpler types supported by Chroma
    metadatas = [{k: str(v) for k, v in m.items()} for m in metadatas]
    ids = [str(i) for i in range(len(df))]

    collection.add(
        documents=documents,
        metadatas=metadatas,
        ids=ids
    )
    print(f"Ingested {len(documents)} records.")

def query_similar_cls(description: str, n_results: int = 3):
    """
    Searches the knowledge base for similar CLs.
    Returns the top matches including Decision and Reasoning.
    """
    collection = get_collection()
    results = collection.query(
        query_texts=[description],
        n_results=n_results
    )
    return results

if __name__ == "__main__":
    # Run standalone to initialize DB
    ingest_data()
    # Test query
    print(query_similar_cls("Unit test update for UI"))
