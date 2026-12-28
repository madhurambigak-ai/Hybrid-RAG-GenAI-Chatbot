
import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_neo4j import Neo4jGraph


# Project paths
PROJECT_DIR = Path(__file__).resolve().parent
FAISS_PATH = PROJECT_DIR / "vectorstore" / "faiss_index"

# Load environment variables
load_dotenv(PROJECT_DIR / ".env")

NEO4J_URI = os.getenv("NEO4J_URI")
NEO4J_USERNAME = os.getenv("NEO4J_USERNAME")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD")
NEO4J_DATABASE = os.getenv("NEO4J_DATABASE", "neo4j")


# Load FAISS vector database
embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
)

vector_store = FAISS.load_local(
    str(FAISS_PATH),
    embeddings,
    allow_dangerous_deserialization=True
)


# Connect to Neo4j
graph = Neo4jGraph(
    url=NEO4J_URI,
    username=NEO4J_USERNAME,
    password=NEO4J_PASSWORD,
    database=NEO4J_DATABASE
)


# Vector retrieval
def retrieve_vector_context(question, k=4):

    documents = vector_store.similarity_search(
        question,
        k=k
    )

    results = []

    for doc in documents:
        results.append({
            "content": doc.page_content,
            "source": doc.metadata.get("source", "Unknown")
        })

    return results


# Graph retrieval
def retrieve_graph_context(question):

    stopwords = {
        "what", "which", "where", "when", "who",
        "how", "does", "the", "are", "is", "for",
        "and", "with", "from", "about", "tell",
        "me", "give", "can", "you", "in", "of"
    }

    keywords = [
        word.lower().strip(".,?!")
        for word in question.split()
        if len(word.strip(".,?!")) > 2
        and word.lower().strip(".,?!") not in stopwords
    ]

    if not keywords:
        return []

    query = """
    MATCH (n)
    WHERE any(k IN keys(n)
        WHERE any(term IN $terms
            WHERE toLower(toString(n[k])) CONTAINS term
        )
    )

    OPTIONAL MATCH (n)-[r]-(m)

    RETURN
        labels(n) AS labels,
        properties(n) AS node,
        type(r) AS relationship,
        labels(m) AS related_labels,
        properties(m) AS related_node

    LIMIT 10
    """

    results = graph.query(
        query,
        params={"terms": keywords}
    )

    return results


# Combined hybrid retrieval
def hybrid_retrieve(
    question,
    use_vector=True,
    use_graph=True
):

    vector_results = []
    graph_results = []

    if use_vector:
        print("Searching FAISS...")
        vector_results = retrieve_vector_context(question)

    if use_graph:
        print("Searching Neo4j...")
        graph_results = retrieve_graph_context(question)

    return {
        "vector_results": vector_results,
        "graph_results": graph_results
    }


# Test the retrieval system
if __name__ == "__main__":

    question = input(
        "\nEnter your agricultural question: "
    )

    results = hybrid_retrieve(question)

    print("\n========== VECTOR RESULTS ==========")

    for index, item in enumerate(
        results["vector_results"], start=1
    ):
        print(f"\nResult {index}:")
        print(item["content"][:500])

    print("\n========== GRAPH RESULTS ==========")

    for index, item in enumerate(
        results["graph_results"], start=1
    ):
        print(f"\nResult {index}:")
        print(item)

    print("\nHybrid retrieval completed!")
