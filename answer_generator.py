
import json

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from hybrid_retriever import hybrid_retrieve


# Initialize OpenAI LLM
llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)


# Create the answer generation prompt
prompt = ChatPromptTemplate.from_template("""
You are a helpful Tamil Nadu Agriculture Schemes Assistant.

Answer the user's question using ONLY the retrieved context below.

Instructions:
1. Give clear and simple answers.
2. Use relevant scheme names and department details.
3. Do not invent scheme benefits, eligibility or funding amounts.
4. If information is missing, clearly say it is not available
   in the retrieved information.
5. Mention when the user should verify current scheme details
   with the official government department.

VECTOR DATABASE CONTEXT:
{vector_context}

KNOWLEDGE GRAPH CONTEXT:
{graph_context}

USER QUESTION:
{question}

Provide a well-structured answer.
""")


def generate_answer(
    question,
    use_vector=True,
    use_graph=True
):

    results = hybrid_retrieve(
        question,
        use_vector=use_vector,
        use_graph=use_graph
    )

    vector_context = "\n\n".join(
        item["content"]
        for item in results["vector_results"]
    )

    graph_context = json.dumps(
        results["graph_results"],
        indent=2,
        ensure_ascii=False,
        default=str
    )

    messages = prompt.format_messages(
        vector_context=vector_context,
        graph_context=graph_context,
        question=question
    )

    response = llm.invoke(messages)

    return {
        "answer": response.content,
        "vector_results": results["vector_results"],
        "graph_results": results["graph_results"]
    }


# Test the complete RAG pipeline
if __name__ == "__main__":

    question = input(
        "\nEnter your agricultural question: "
    )

    print("\nGenerating answer...\n")

    answer = generate_answer(question)

    print("========== FINAL ANSWER ==========")
    print(answer)
