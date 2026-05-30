from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

# Load PDF
loader = PyPDFLoader("sample.pdf")
documents = loader.load()

print("Pages Loaded:", len(documents))
dir
# Split into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)

print("Chunks Created:", len(chunks))

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# FAISS Vector Store
vector_db = FAISS.from_documents(chunks, embeddings)

# Query
query = input("Ask a question about the PDF: ")

results = vector_db.similarity_search(query, k=2)

print("\nResults:\n")

for i, doc in enumerate(results, 1):
    print(f"Result {i}")
    print(doc.page_content)
    print("-" * 50)