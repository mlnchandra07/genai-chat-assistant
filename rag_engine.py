from sklearn.metrics.pairwise import cosine_similarity
from vector_store import get_vectors

def retrieve_chunks(query_embedding, top_k=3):

    vectors = get_vectors()

    scores = []

    for v in vectors:

        sim = cosine_similarity(
            [query_embedding],
            [v["embedding"]]
        )[0][0]

        scores.append((sim, v["text"]))

    scores.sort(reverse=True)

    return scores[:top_k]