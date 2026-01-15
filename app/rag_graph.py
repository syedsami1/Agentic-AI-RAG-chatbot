from typing import List, TypedDict
from langgraph.graph import StateGraph

from app.llm import load_llm
from app.vector_store import get_chroma_collection


# ---------- State ----------
class RAGState(TypedDict):
    question: str
    contexts: List[str]
    answer: str
    confidence: float


# ---------- Singletons ----------
collection = get_chroma_collection()
llm = load_llm()


# ---------- Nodes ----------
def retrieve(state: RAGState):
    results = collection.query(
        query_texts=[state["question"]],
        n_results=6,
        include=["documents"]
    )

    docs = results.get("documents", [[]])[0]

    bad_phrases = [
        "table of contents",
        "introduction",
        "source:",
        "mckinsey",
        "practical applications",
        "your readiness"
    ]

    cleaned_docs = []
    for d in docs:
        text = d.replace("\n", " ").strip()
        if len(text) < 80:
            continue
        if any(bp in text.lower() for bp in bad_phrases):
            continue
        cleaned_docs.append(text)

    return {"contexts": cleaned_docs[:4]}


def generate(state: RAGState):
    if not state.get("contexts"):
        return {
            "answer": "I don’t know based on the document.",
            "confidence": 0.0
        }

    context_text = "\n\n".join(state["contexts"])

    prompt = f"""
You are a strict retrieval-based AI assistant.

RULES:
- Answer ONLY using the provided context.
- The answer MUST start with a clear definition.
- Preserve exact terminology from the context.
- Do NOT rename or rephrase key terms.
- Do NOT list applications or benefits unless asked.
- If the definition is not clearly present, say:
  "I don’t know based on the document."
  

Context:
{context_text}

Question:
{state['question']}

Answer:
"""

    raw = llm(prompt)[0]["generated_text"]
    answer = raw.split("Answer:")[-1].strip()
    answer = answer.split("\n\n")[0]

    # relaxed but safe definition check
    definition_markers = ["refers to", "is a", "is an", "defined as"]

    if not any(m in answer.lower() for m in definition_markers):
        return {
            "answer": "I don’t know based on the document.",
            "confidence": 0.0
        }

    confidence = round(
        min(0.95, 0.4 + 0.15 * len(state["contexts"])),
        2
    )

    return {
        "answer": answer,
        "confidence": confidence
    }


# ---------- Graph ----------
def build_graph():
    graph = StateGraph(RAGState)

    graph.add_node("retrieve", retrieve)
    graph.add_node("generate", generate)

    graph.set_entry_point("retrieve")
    graph.add_edge("retrieve", "generate")
    graph.set_finish_point("generate")

    return graph.compile()
