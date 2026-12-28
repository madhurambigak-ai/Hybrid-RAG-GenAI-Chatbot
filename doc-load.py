
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Step 1: Load the Markdown document
file_path = "data/tn_agri_schemes.md"

loader = TextLoader(file_path, encoding="utf-8")
documents = loader.load()

print("Document loaded successfully!")
print("Number of documents:", len(documents))

# Step 2: Split the document into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = text_splitter.split_documents(documents)

print("\nText splitting completed!")
print("Total number of chunks:", len(chunks))

# Step 3: Display the first chunk
print("\nSample chunk:")
print(chunks[0].page_content)

# Step 4: Display metadata
print("\nChunk metadata:")
print(chunks[0].metadata)
