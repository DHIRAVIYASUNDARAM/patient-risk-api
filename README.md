# Patient Risk Scoring API

A production-ready REST API that predicts patient risk scores using cosine similarity against a reference patient dataset.

---

## Project Description

Given a patient's age, blood pressure, and cholesterol level, the API:
- Compares the input against a reference dataset of patients
- Finds the top 3 most similar patients using cosine similarity
- Returns a risk score (mean risk of the top 3 matches) and details of the similar patients

---

## Setup Steps

### 1. Clone the repository

```bash
git clone https://github.com/your-username/patient-risk-api.git
cd patient-risk-api
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run Command

```bash
uvicorn app.main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

Interactive docs (Swagger UI): `http://127.0.0.1:8000/docs`

---

## API Endpoints

### `GET /`

Health check endpoint.

**Response:**
```json
{
  "message": "Patient Risk Scoring API is running."
}
```

---

### `POST /predict`

Predicts the risk score for a patient.

**Request Body:**

| Field  | Type  | Constraints         | Description          |
|--------|-------|---------------------|----------------------|
| age    | float | 0 < age < 120       | Patient age in years |
| bp     | float | > 0                 | Blood pressure       |
| chol   | float | > 0                 | Cholesterol level    |

---

## Sample Request & Response

### Request

```bash
curl -X POST "http://127.0.0.1:8000/predict" \
     -H "Content-Type: application/json" \
     -d '{"age": 55, "bp": 138, "chol": 235}'
```

### Response

```json
{
  "risk_score": 0.45,
  "similar_patients": [
    {
      "age": 55,
      "bp": 140,
      "chol": 240,
      "risk": 0.5,
      "similarity": 0.9999
    },
    {
      "age": 52,
      "bp": 135,
      "chol": 230,
      "risk": 0.4,
      "similarity": 0.9998
    },
    {
      "age": 58,
      "bp": 145,
      "chol": 250,
      "risk": 0.55,
      "similarity": 0.9997
    }
  ]
}
```

---

## Project Structure

```
patient-risk-api/
├── app/
│   ├── main.py                  # FastAPI app and routes
│   ├── schemas/
│   │   └── patient.py           # Pydantic request model
│   ├── services/
│   │   └── risk_service.py      # Core risk scoring logic
│   ├── models/
│   │   └── similarity.py        # Cosine similarity computation
│   ├── data/
│   │   └── dataset.py           # Reference patient dataset
│   └── utils/
│       └── preprocess.py        # Feature vector conversion
├── requirements.txt
└── README.md
```

---

## Tech Stack

- **FastAPI** — Web framework
- **Pydantic** — Data validation
- **scikit-learn** — Cosine similarity
- **NumPy** — Numerical operations
- **Uvicorn** — ASGI server
