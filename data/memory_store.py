from data.rag_pipeline import query_similar_cls, ingest_data

class MemoryStore:
    def __init__(self):
        # Ensure data is loaded
        ingest_data()
    
    def retrieve_memory(self, context_query: str):
        """
        Retrieves relevant historical memories (CL decisions) based on the context query.
        """
        results = query_similar_cls(context_query, n_results=3)
        
        # Format results for the agent
        formatted_memories = []
        if results['documents']:
            for i in range(len(results['documents'][0])):
                doc = results['documents'][0][i]
                meta = results['metadatas'][0][i]
                formatted_memories.append(f"Historical Case (Decision: {meta['Decision']}): {doc} | Reason: {meta['Reasoning']}")
        
        return "\n".join(formatted_memories)

    def append_event(self, session_data):
        """
        In a real system, this would write back to the RAG loop.
        For now, we just log it.
        """
        print(f"[Memory] Appending new event to session storage: {session_data}")
        # Logic to append to CSV and re-ingest could go here
