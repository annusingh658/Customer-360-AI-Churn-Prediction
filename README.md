# Customer 360 Analytics & AI Churn Prediction

An end-to-end Customer Analytics and Machine Learning application that analyzes customer behavior, performs RFM-based segmentation, identifies potential churn risks, and generates customer-level predictions through a deployed REST API.

## 🚀 Live Application

- **Live Dashboard:** [Customer 360 Analytics](https://customer-360-ai-churn-prediction-nfnypc8akvx6bewvbs7d2h.streamlit.app/)
- **FastAPI Backend:** [Live API](https://customer-360-ai-churn-prediction.onrender.com/)
- **API Documentation:** [Swagger UI](https://customer-360-ai-churn-prediction.onrender.com/docs)
- **GitHub Repository:** [Customer 360 AI Churn Prediction](https://github.com/annusingh658/Customer-360-AI-Churn-Prediction)

## 📌 Project Overview

Customer 360 Analytics provides a unified view of customer behavior and business performance.

The application combines data analysis, RFM segmentation, machine learning, and API integration to understand customer activity and identify customers who may be at risk of becoming inactive.

Users can explore customer segments, analyze churn-risk distributions, view business insights, and generate predictions for new customer information.

## 🎯 Key Features

- **Customer Dashboard:** Displays customer KPIs and business metrics.
- **Customer Segmentation:** Groups customers into Champions, Loyal, Potential Loyal, and At Risk segments.
- **RFM Analysis:** Uses Recency, Frequency, and Monetary values to understand customer purchasing behavior.
- **Churn Risk Analysis:** Visualizes high-risk and low-risk customer distributions.
- **Machine Learning Prediction:** Uses a trained Random Forest classification model.
- **REST API Integration:** Connects Streamlit with FastAPI using HTTP POST requests.
- **Interactive Visualizations:** Uses Plotly for charts and customer analytics.
- **Business Insights:** Highlights high-risk customer segments and retention opportunities.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Plotly |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn, Random Forest |
| Backend | FastAPI |
| API Communication | REST API, Requests |
| Model Serialization | Joblib |
| API Testing | Postman |
| Deployment | Streamlit Community Cloud, Render |
| Version Control | Git, GitHub |

## 🏗️ System Architecture

```text
             Customer
                 |
                 v
       Streamlit Dashboard
                 |
                 v
          Customer Input
                 |
                 v
          HTTP POST Request
                 |
                 v
          FastAPI Backend
                 |
                 v
       Random Forest Model
           (Joblib Model)
                 |
                 v
       Prediction + Probability
                 |
                 v
          JSON API Response
                 |
                 v
       Streamlit Dashboard
```

## 📊 Dataset Information

The project uses a customer dataset containing 500 customer records.

Important features include:

- customer_id
- age
- city
- customer_segment
- Recency
- Frequency
- Monetary
- RFM_Score
- Churn_Prediction
- Churn_Probability
- Risk_Level

## 🤖 Machine Learning Model

A Random Forest Classifier is used to generate customer inactivity-based predictions.

**Model input features:**

1. Age
2. Recency
3. Frequency
4. Monetary
5. RFM Score

**Model workflow:**

1. Load customer data using Pandas.
2. Prepare the input features.
3. Train the Random Forest classification model.
4. Save the trained model using Joblib.
5. Load the saved model in FastAPI.
6. Receive new customer information through an API request.
7. Generate a prediction and class probabilities.
8. Return the results as JSON.

### Important Model Limitation

The current training target is created using a Recency threshold (75th percentile). Recency is also included as an input feature.

Therefore, the model currently learns an inactivity-based classification rule. Its predictions should be interpreted as an inactivity or churn-risk proxy, not verified customer cancellation.

## 🔌 FastAPI Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| POST | `/predict` | Predict customer inactivity class |
| GET | `/docs` | Interactive API documentation |

### Sample API Request

```json
{
  "age": 58,
  "Recency": 123,
  "Frequency": 6,
  "Monetary": 557684,
  "RFM_Score": 3
}
```

### Sample API Response

```json
{
  "predicted_class": 1,
  "class_probabilities": {
    "0": 0.0,
    "1": 1.0
  }
}
```

The actual response probabilities depend on the input and trained model.

## 📁 Project Structure

```text
Customer-360-AI-Churn-Prediction/
│
├── app.py
├── main.py
├── test_model.py
├── churn_model.pkl
├── customer_churn_prediction.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/annusingh658/Customer-360-AI-Churn-Prediction.git
```

### 2. Navigate to the project directory

```bash
cd Customer-360-AI-Churn-Prediction
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the FastAPI backend locally

```bash
uvicorn main:app --reload
```

API documentation:

http://127.0.0.1:8000/docs

### 7. Run the Streamlit dashboard

Open another terminal and execute:

```bash
streamlit run app.py
```

The dashboard will open at:

http://localhost:8501

The deployed dashboard is configured to use the public Render API URL.

## 🌐 Deployment

The application is deployed using two platforms:

**Frontend – Streamlit Community Cloud**

- Hosts the interactive analytics dashboard.
- Provides the public application URL.
- Connects to the FastAPI backend.

**Backend – Render**

- Hosts the FastAPI application.
- Loads the saved Random Forest model.
- Processes customer prediction requests.
- Returns predictions and probabilities through JSON responses.

## 🧪 API Testing

The FastAPI endpoint was tested using Postman.

Testing includes:

- Successful POST prediction requests.
- JSON request body validation.
- Missing required field validation.
- Prediction response verification.

## 💡 Business Insights

The application helps identify:

- Customers with high inactivity risk.
- Customer segments requiring retention campaigns.
- Purchasing behavior using RFM analysis.
- Opportunities for targeted customer engagement.

## 🔮 Future Improvements

- Train the model using verified historical churn labels.
- Improve model evaluation using suitable validation methods.
- Add more customer behavior features.
- Integrate a live database.
- Add customer-level filtering and downloadable reports.
- Improve prediction monitoring and model performance.

## 👩‍💻 Author

**Annu Singh**

B.Tech – Artificial Intelligence and Machine Learning

- GitHub: [annusingh658](https://github.com/annusingh658)
- LinkedIn: [Annu Singh](https://linkedin.com/in/annu-singh-936283365/)