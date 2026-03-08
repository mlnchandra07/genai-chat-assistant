vector_store = []

def add_vector(text, embedding):

    vector_store.append({
        "text": text,
        "embedding": embedding
    })

def get_vectors():
    return vector_store