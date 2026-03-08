import json
from flask import Flask, request, jsonify, render_template

from embeddings import generate_embedding
from rag_engine import retrieve_chunks
from prompt_builder import build_prompt
from vector_store import add_vector
from utils.chunking import chunk_document

import openai

app = Flask(__name__)

conversation_history = {}

# Load documents
with open("docs.json") as f:
    docs = json.load(f)

for doc in docs:

    chunks = chunk_document(doc["content"])

    for chunk in chunks:

        emb = generate_embedding(chunk)

        add_vector(chunk, emb)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():

    data = request.json

    session_id = data.get("sessionId")
    message = data.get("message")

    if not message:
        return jsonify({"error": "Message required"}), 400

    query_embedding = generate_embedding(message)

    retrieved = retrieve_chunks(query_embedding)

    context = "\n".join([r[1] for r in retrieved])

    history = conversation_history.get(session_id, [])

    prompt = build_prompt(context, history, message)

    try:

        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            temperature=0.2,
            messages=[{"role": "user", "content": prompt}]
        )

        reply = response["choices"][0]["message"]["content"]

    except Exception as e:

        return jsonify({"error": str(e)}), 500

    history.append({"user": message, "assistant": reply})

    conversation_history[session_id] = history[-5:]

    return jsonify({
        "reply": reply,
        "retrievedChunks": len(retrieved),
        "tokensUsed": response["usage"]["total_tokens"]
    })


if __name__ == "__main__":
    app.run(debug=True)