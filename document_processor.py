from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer

load_dotenv()

class DocumentProcessor:
    def __init__(self, pdf_path):
        self.pdf_path = pdf_path
        self.model = SentenceTransformer('BAAI/bge-small-en-v1.5')

    def load(self):
        loader = PyPDFLoader(self.pdf_path)
        return loader.load()

    def chunk(self, docs):
        splitter = RecursiveCharacterTextSplitter(
            chunk_size=800,
            chunk_overlap=150
        )
        return splitter.split_documents(docs)

    def embed(self, chunks):
        texts = [c.page_content for c in chunks]
        return self.model.encode(texts)

# if __name__ == "__main__":
#     pdf_path = './data/Attention-is-all-you-need-Paper.pdf'
#     p=DocumentProcessor(pdf_path)
#     docs = p.load()
#     chunks = p.chunk(docs)
#     embed = p.embed(chunks)
#     print(embed)