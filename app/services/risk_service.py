import numpy as np

from app.data.dataset import load_data
from app.utils.preprocess import to_vector
from app.models.similarity import compute_cosine_similarity
from app.schemas.patient import PatientInput


def compute_risk(patient: PatientInput) -> dict:
    """
    Computes the risk score for an input patient by:
    1. Loading the reference dataset.
    2. Preprocessing the input and dataset into numeric vectors.
    3. Computing cosine similarity between the input and all dataset patients.
    4. Selecting the top 3 most similar patients.
    5. Returning the mean risk score of the top 3, along with their details.

    Args:
        patient: A validated PatientInput schema instance.

    Returns:
        A dict with:
            - risk_score (float): Mean risk of top 3 similar patients.
            - similar_patients (list): Top 3 similar patients with their details.
    """
    dataset = load_data()

    input_dict = {
        "age": patient.age,
        "bp": patient.bp,
        "chol": patient.chol
    }
    input_vector = to_vector(input_dict)

    dataset_vectors = [to_vector(p) for p in dataset]

    similarity_scores = compute_cosine_similarity(input_vector, dataset_vectors)

    scored_patients = [
        {**dataset[i], "similarity": round(similarity_scores[i], 4)}
        for i in range(len(dataset))
    ]

    top_3 = sorted(scored_patients, key=lambda x: x["similarity"], reverse=True)[:3]

    risk_score = float(np.mean([p["risk"] for p in top_3]))

    return {
        "risk_score": round(risk_score, 4),
        "similar_patients": top_3
    }
