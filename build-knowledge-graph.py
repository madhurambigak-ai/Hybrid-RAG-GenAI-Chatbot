
import os
from pathlib import Path
from dotenv import load_dotenv

from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph

# 1. Load environment variables
PROJECT_DIR = Path(__file__).resolve().parent
load_dotenv(PROJECT_DIR / ".env")

# 2. Read Neo4j credentials
NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")

if not all([NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD]):
    raise ValueError("Neo4j credentials missing in .env")

if not os.getenv("OPENAI_API_KEY"):
    raise ValueError("OpenAI API key missing in .env")

# 3. Load agricultural scheme document
file_path = PROJECT_DIR / "data" / "tn_agri_schemes.md"

loader = TextLoader(str(file_path), encoding="utf-8")
documents = loader.load()

print("Agricultural document loaded!")

# 4. Split document into chunks
splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=150
)

chunks = splitter.split_documents(documents)

print("Total chunks:", len(chunks))

# 5. Initialize OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

# 6. Configure entity and relationship extraction
graph_transformer = LLMGraphTransformer(
    llm=llm,
    allowed_nodes=[
        "Scheme",
        "Crop",
        "Department",
        "Location",
        "Farmer",
        "Benefit",
        "Subsidy",
        "Institution"
    ],
    allowed_relationships=[
        "SUPPORTS",
        "IMPLEMENTED_BY",
        "AVAILABLE_IN",
        "BENEFITS",
        "PROVIDES",
        "RELATED_TO"
    ]
)

print("Extracting entities and relationships...")

# 7. Convert document chunks into graph documents
graph_documents = graph_transformer.convert_to_graph_documents(chunks)

print("Graph extraction completed!")
print("Graph documents generated:", len(graph_documents))

# 8. Connect to Neo4j
graph = Neo4jGraph(
     url=NEO4J_URI,
    username=NEO4J_USERNAME,
    password=NEO4J_PASSWORD,
    database="b0f94c4f"
)

# 9. Store graph documents in Neo4j
graph.add_graph_documents(
    graph_documents,
    baseEntityLabel=True,
    include_source=True
)

print("\nKnowledge Graph stored successfully in Neo4j!")

# 10. Display graph statistics
result = graph.query("""
MATCH (n)
RETURN count(n) AS total_nodes
""")

print("Total nodes:", result[0]["total_nodes"])

result = graph.query("""
MATCH ()-[r]->()
RETURN count(r) AS total_relationships
""")

print("Total relationships:", result[0]["total_relationships"])

graph.close()
