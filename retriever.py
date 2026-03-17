from tavily import TavilyClient
from sentence_transformers import SentenceTransformer
from dotenv import load_dotenv
import os

load_dotenv()

class InfoRetriever:
    def __init__(self):
        self.web = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
        self.embedder = SentenceTransformer('BAAI/bge-small-en-v1.5')

    def search_vectorstore(self, vdb, query):
        return vdb.query(query, self.embedder.encode)

    def search_web(self, query):
        result = self.web.search(query=query, max_results=5)
        return [item['content'] for item in result['results']]

# if __name__ == "__main__":
#     retriever = InfoRetriever()
#     print(retriever.search_web("What is Transformer Attention?"))