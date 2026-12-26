# Customer 360 Analytics & AI Churn Prediction

An end-to-end Customer Analytics application built using Python, Machine Learning, FastAPI, Streamlit, and Pandas. The project analyzes customer behavior, performs RFM-based segmentation, visualizes customer risk, and provides interactive ML predictions through a REST API.

## Project Overview

Customer 360 provides a unified view of customer data and helps analyze customer purchasing behavior and inactivity risk.

The application combines data analytics, machine learning, backend API development, and an interactive frontend into one solution.

## Key Features

- **Customer Analytics:** Analyze customer behavior and purchasing patterns.
- **RFM Segmentation:** Segment customers using Recency, Frequency, and Monetary values.
- **Customer Risk Analysis:** Visualize customer risk categories.
- **AI Prediction:** Generate predictions using a trained Random Forest classifier.
- **FastAPI Backend:** Expose ML predictions through REST API endpoints.
- **Streamlit Frontend:** Interactive dashboard and customer prediction interface.
- **API Testing:** Test endpoints and request validation using Postman.
- **Business Insights:** Identify customer segments requiring retention attention.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly, Streamlit |
| Machine Learning | Scikit-learn, Random Forest |
| Backend | FastAPI |
| API Testing | Postman |
| Model Storage | Joblib |
| Data Storage | CSV |
| Version Control | Git, GitHub |

## Project Architecture

```text
Customer Data (CSV)
        |
        v
Data Processing (Pandas)
        |
        v
Customer Analytics
        |
        v
Machine Learning Model
(Random Forest)
        |
        v
Saved Model (churn_model.pkl)
        |
        v
FastAPI Backend
        |
        v
POST /predict
        |
        v
Streamlit Frontend
        |
        v
Prediction & Risk Visualization
```

## Machine Learning Features

The model uses the following input features:

- Age
- Recency
- Frequency
- Monetary
- RFM Score

The trained Random Forest model generates a predicted class and class probabilities.

**Model limitation:** The current training target is derived from a Recency threshold (75th percentile). Therefore, the prediction represents an inactivity-based risk proxy, not verified customer cancellation or actual churn.

## API Endpoints

Base URL: `http://127.0.0.1:8000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API status |
| POST | `/predict` | Generate customer prediction |
| GET | `/docs` | Interactive API documentation |

### Sample Prediction Request

```json
{
    "age": 58,
    "Recency": 123,
    "Frequency": 6,
    "Monetary": 557684,
    "RFM_Score": 3
}
```

## Project Structure

```text
customer 360 api/
│
├── app.py
├── main.py
├── test_model.py
├── churn_model.pkl
├── customer_churn_prediction.csv
├── .gitignore
└── .venv/
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/annusingh658/Customer-360-AI-Churn-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Customer-360-AI-Churn-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows)

```powershell
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install streamlit pandas plotly fastapi uvicorn requests "scikit-learn==1.7.2" joblib
```

### 6. Start FastAPI

Open the first terminal:

```bash
uvicorn main:app --reload
```

API documentation:

`http://127.0.0.1:8000/docs`

### 7. Start Streamlit

Open a second terminal:

```bash
streamlit run app.py
```

Application URL:

`http://localhost:8501`

## API Testing

The FastAPI endpoints were tested using Postman, including:

- Successful customer prediction request.
- Missing required field validation.
- API status check.

## Future Improvements

- Use genuine customer churn labels for model training.
- Improve model evaluation and validation.
- Connect customer data to a SQL database.
- Add dynamic dashboard metrics and visualizations.
- Deploy the application online.
- Improve business recommendations using customer analytics.

## Author

**Annu Singh**

B.Tech – Artificial Intelligence & Machine Learning

GitHub: https://github.com/annusingh658

LinkedIn: https://linkedin.com/in/annu-singh-936283365/

---

