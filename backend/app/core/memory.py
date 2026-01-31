import chromadb
from chromadb.utils import embedding_functions
import os

class MemoryManager:
    def __init__(self, collection_name="agent_memory"):
        self.persist_directory = os.path.join(os.getcwd(), "data", "chroma_db")
        # Ensure directory exists
        os.makedirs(self.persist_directory, exist_ok=True)
        
        self.client = chromadb.PersistentClient(path=self.persist_directory)
        
        # Use default embedding function (all-MiniLM-L6-v2) or specific one
        self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
        
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            embedding_function=self.embedding_fn
        )

    def add_memory(self, text: str, metadata: dict = None):
        """
        Add a text memory to the vector store.
        """
        import time
        if metadata is None:
            metadata = {}
            
        # Ensure metadata is not empty (ChromaDB requirement in some versions)
        if not metadata:
            metadata = {"timestamp": time.time()}
            
        # Basic ID generation based on count (simple for demo)
        existing_count = self.collection.count()
        doc_id = f"mem_{existing_count + 1}_{int(time.time())}"
        
        self.collection.add(
            documents=[text],
            metadatas=[metadata],
            ids=[doc_id]
        )
        return doc_id

    def search_memory(self, query: str, n_results: int = 3):
        """
        Retrieve relevant memories.
        """
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        # Flatten results for easier consumption
        memories = []
        if results["documents"]:
            for i, doc in enumerate(results["documents"][0]):
                memories.append(doc)
        return memories

# Singleton
_memory_instance = None

def get_memory_manager():
    global _memory_instance
    if _memory_instance is None:
        _memory_instance = MemoryManager()
    return _memory_instance
