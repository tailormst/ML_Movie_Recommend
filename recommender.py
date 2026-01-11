import pickle
import numpy as np

# Load data
movies = pickle.load(open("model/movies.pkl", "rb"))
similarity = pickle.load(open("model/similarity.pkl", "rb"))

# Precompute lookup
title_to_index = {title: idx for idx, title in enumerate(movies['title'])}

def recommend(movie, top_k=5):
    if movie not in title_to_index:
        return []

    idx = title_to_index[movie]
    distances = similarity[idx]

    # Fast top-k
    top_indices = np.argpartition(distances, -(top_k + 1))[-(top_k + 1):]
    top_indices = top_indices[np.argsort(distances[top_indices])[::-1]]

    recommendations = []
    for i in top_indices:
        if i != idx:
            recommendations.append(movies.iloc[i].title)
        if len(recommendations) == top_k:
            break

    return recommendations
