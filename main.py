from openai import embeddings

from document_processor import DocumentProcessor
from generator import ResponseGenerator
from retriever import InfoRetriever
from router import QueryRouter
from vectorstore import VectorStoreDB

PDF_PATH='./data/Attention-is-all-you-need-Paper.pdf'
def setup_vectorstore():
    print("-------------Loading and processing PDF---------")
    processor = DocumentProcessor(PDF_PATH)
    docs=processor.load()
    chunks=processor.chunk(docs)
    embeddings=processor.embed(chunks)

    vdb = VectorStoreDB()
    vdb.add(chunks,embeddings)
    print("VectorStore is ready")
    return vdb

def main():
    vdb=setup_vectorstore()
    router = QueryRouter()
    retriever = InfoRetriever()
    generator = ResponseGenerator()

    print("\ Ask Your Question: ")
    query=input(">>> ")
    source = router.route(query)
    print(f"\n Router Selected -> {source.upper()} \n")

    if source == "vectorstore":
        context_list = retriever.search_vectorstore(vdb, query)
    else:
        context_list = retriever.search_web(query)

    context = "\n".join(context_list)
    answer = generator.generate(query,context)

    print("\n ===================================")
    print("AI Response: ")
    print("======================================")
    print(answer)

if __name__ == "__main__":
    main()
