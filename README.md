# 🩺 Patient Risk Scoring API + UI

A full-stack machine learning application that predicts patient risk scores by identifying clinically similar patient profiles using cosine similarity. The system exposes a REST API using FastAPI and provides an interactive UI using Streamlit.


## 🚀 Features

- FastAPI backend with RESTful endpoints  
- Cosine similarity–based patient risk scoring  
- Structured data preprocessing pipeline  
- Real-time prediction interface using Streamlit  
- Modular and scalable project architecture  

## 🧠 How It Works

1. User inputs patient data (age, blood pressure, cholesterol)  
2. Input is converted into a numerical feature vector  
3. Cosine similarity is computed against existing patient dataset  
4. Top 3 most similar patients are selected  
5. Risk score is calculated as the average of similar patients' risks  


## 🛠️ Tech Stack

- **Language:** Python  
- **Backend:** FastAPI  
- **Machine Learning:** Scikit-learn  
- **Frontend/UI:** Streamlit  
- **Libraries:** NumPy, Requests  

## 📂 Project Structure

```

patient-risk-api/
│── app/
│   ├── main.py
│   ├── schemas/
│   ├── services/
│   ├── models/
│   ├── data/
│   └── utils/
│
│── ui/
│   └── app.py
│
│── requirements.txt
│── README.md

```

---

## ▶️ Running the Project Locally

### 1️⃣ Clone the Repository

```

git clone [https://github.com/DHIRAVIYASUNDARAM/patient-risk-api.git](https://github.com/DHIRAVIYASUNDARAM/patient-risk-api.git)
cd patient-risk-api

```

---

### 2️⃣ Create Virtual Environment

```

python -m venv .venv
.venv\Scripts\activate

```

---

### 3️⃣ Install Dependencies

```

pip install -r requirements.txt
pip install streamlit requests

```

---

### 4️⃣ Run Backend (FastAPI)

```

uvicorn app.main:app --reload

```

---

### 5️⃣ Run Frontend (Streamlit)

```

streamlit run ui/app.py

```

---

## 🌐 Access the Application

- API Documentation (Swagger UI):  
  http://127.0.0.1:8000/docs  

- Streamlit UI:  
  http://localhost:8501  

---

## 📌 Example API Request

```

POST /predict

````

### Request Body:
```json
{
  "age": 50,
  "bp": 150,
  "chol": 230
}
````

### Response:

```json
{
  "risk_score": 0.25,
  "similar_patients": [...]
}
```

---

## ⚠️ Limitations

* Uses a small synthetic dataset
* No feature scaling (similarity scores may be biased)
* No database or persistent storage
* No authentication or security layer

---

## 🔮 Future Improvements

* Apply feature scaling (StandardScaler / MinMaxScaler)
* Integrate real-world healthcare datasets
* Add database support (PostgreSQL / MongoDB)
* Implement authentication and role-based access
* Dockerize and deploy to cloud (AWS / GCP)

---

## 📜 License

This project is for educational and demonstration purposes.

---

## 👨‍💻 Author

**Dhiraviya S**
GitHub: [https://github.com/DHIRAVIYASUNDARAM](https://github.com/DHIRAVIYASUNDARAM)


