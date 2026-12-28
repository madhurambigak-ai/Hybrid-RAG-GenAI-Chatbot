
import os
from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

# 1. Load environment variables
PROJECT_DIR = Path(__file__).resolve().parent
load_dotenv(PROJECT_DIR / ".env")

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Check your .env file.")

# 2. Load Markdown document
file_path = PROJECT_DIR / "data" / "tn_agri_schemes.md"

loader = TextLoader(str(file_path), encoding="utf-8")
documents = loader.load()

print("Document loaded successfully!")

# 3. Split document into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = text_splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# 4. Generate OpenAI embeddings
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small",
    api_key=api_key
)

print("Generating embeddings...")

# 5. Create FAISS vector database
vector_db = FAISS.from_documents(
    documents=chunks,
    embedding=embeddings
)

# 6. Save FAISS database
vectorstore_path = PROJECT_DIR / "vectorstore" / "faiss_index"
vectorstore_path.parent.mkdir(parents=True, exist_ok=True)

vector_db.save_local(str(vectorstore_path))

print("\nFAISS vector database created successfully!")
print("Saved location:", vectorstore_path)
print("Total indexed chunks:", vector_db.index.ntotal)
