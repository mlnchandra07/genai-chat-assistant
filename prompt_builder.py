def build_prompt(context, history, question):

    prompt = f"""

You are an AI assistant that answers questions ONLY using the provided context.

Context:
{context}

Conversation History:
{history}

User Question:
{question}

Instructions:
If the answer is not present in the context, respond:
"I do not have enough information to answer that."

Answer clearly and concisely.

"""

    return prompt