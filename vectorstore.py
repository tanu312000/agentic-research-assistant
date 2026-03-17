import chromadb
from sentence_transformers import SentenceTransformer

class VectorStoreDB:
    def __init__(self, persist_directory="./vectorstore"):
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name="research_assistant")

    def add(self,chunks,embeddings):
        ids = [str(i) for i in range(len(chunks))]
        texts= [c.page_content for c in chunks]

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=texts
        )

    def query(self, query, embedding_fn):
        query_embedding = embedding_fn([query])[0]
        result=self.collection.query(
            query_embeddings=[query_embedding],
            n_results=5
        )
        return result["documents"][0]

class DummyCheck:
    def __init__(self, text):
        self.page_content = text

# if __name__ == "__main__":
#     embed = SentenceTransformer("BAAI/bge-small-en-v1.5")
#     chunks = [
#         DummyCheck(""),
#         DummyCheck(""),
#         DummyCheck(""),
#         DummyCheck(""),
#         DummyCheck("")
#     ]
#     print("Embeddings")
#     embeddings = embed.encode([c.page_content for c in chunks])
#     print(embeddings)
#     print("Initializing Vectorstore")
#     vdb = VectorStoreDB()
#     vdb.add(chunks, embeddings)
#     test_query = "What is Transformer Attention?"
#     print(f"Searching for : {test_query}")
#     result = vdb.query(test_query, embed.encode)
#     print("-", result)
