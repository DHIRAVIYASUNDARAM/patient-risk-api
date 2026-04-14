from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


def compute_cosine_similarity(input_vector: list, dataset_vectors: list) -> list:
    """
    Computes cosine similarity between the input vector and each vector in the dataset.

    Args:
        input_vector: A single patient feature vector [age, bp, chol].
        dataset_vectors: A list of patient feature vectors from the dataset.

    Returns:
        A list of similarity scores (floats), one per dataset entry.
    """
    input_array = np.array(input_vector).reshape(1, -1)
    dataset_array = np.array(dataset_vectors)

    similarities = cosine_similarity(input_array, dataset_array)
    return similarities[0].tolist()
