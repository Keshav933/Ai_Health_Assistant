# 🩺 AI Health Assistant

An AI-powered web application that predicts possible diseases from user-reported symptoms, using a **Random Forest** machine learning model trained on a symptom–disease dataset. Built with **Flask**, it returns a predicted disease, confidence score, disease description, precautions, a severity score, and general health advice — all through a clean, interactive web interface.

---

## ✨ Features

- 🔍 **Symptom search & autocomplete** — type-ahead symptom picker powered by a live `/symptoms` API endpoint
- 🤖 **ML-based disease prediction** — Random Forest classifier trained on 130+ symptoms across 41 diseases
- 📊 **Top-5 predictions with confidence scores** — see alternative possible conditions, not just the top guess
- 📄 **Disease description & precautions** — auto-fetched from a medical reference dataset
- ⚕️ **Severity scoring & health advice** — computes a severity score from selected symptoms and gives tailored recommendations
- ✅ **Form validation** — name, age, and symptom input are validated server-side with helpful error messages
- 💻 **Responsive UI** — built with Bootstrap-based templates and custom CSS/JS

---

## 🏗️ Tech Stack

| Layer            | Technology                          |
|-------------------|--------------------------------------|
| Backend           | Python, Flask                       |
| Machine Learning   | scikit-learn (RandomForestClassifier), pandas, numpy, joblib |
| Frontend           | HTML, CSS, JavaScript, Bootstrap    |
| Data Visualization (training) | matplotlib                |

---

## 📂 Project Structure

```
ai_health/
├── app.py                     # Flask application & routes
├── predict.py                 # Loads model, validates symptoms, runs predictions
├── medical_data.py             # Loads descriptions, precautions, severity data
├── train_model.py             # Script to train and export the ML model
├── requirements.txt            # Python dependencies
│
├── Data/
│   ├── Training.csv            # Training dataset (symptoms x diseases)
│   ├── Testing.csv             # Testing dataset
│   └── dataset.csv             # Raw source dataset
│
├── MasterData/
│   ├── symptom_Description.csv   # Disease descriptions
│   ├── symptom_precaution.csv    # Recommended precautions per disease
│   └── Symptom_severity.csv      # Severity weight per symptom
│
├── model/
│   ├── disease_model.pkl        # Trained RandomForestClassifier
│   ├── symptom_columns.pkl      # Ordered list of symptom feature names
│   └── disease_classes.pkl      # List of disease labels
│
├── templates/
│   ├── base.html               # Base layout
│   ├── index.html              # Home page with symptom input form
│   └── result.html              # Prediction results page
│
└── static/
    ├── css/                    # Stylesheets
    ├── js/script.js             # Symptom autocomplete logic
    └── images/                 # UI assets
```

---

## ⚙️ How It Works

1. **User input** — the user enters their name, age, gender, and selects one or more symptoms via a searchable autocomplete field on the home page.
2. **Validation** — `app.py` validates the name (letters only), age (1–120), and checks that all entered symptoms exist in the trained symptom list.
3. **Prediction** — `predict.py` converts the selected symptoms into a binary feature vector and feeds it to the trained Random Forest model to predict the most likely disease, along with a confidence score and the top 5 most probable diseases.
4. **Enrichment** — `medical_data.py` looks up the disease description and precautions, and calculates a severity score based on the weights of the reported symptoms.
5. **Result** — all of this is rendered on the results page: predicted disease, confidence %, top-5 alternatives, description, precautions, severity score, and health advice.

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/ai_health.git
cd ai_health

# 2. Create and activate a virtual environment (recommended)
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
```

### Running the App

```bash
python app.py
```

The app will start in debug mode at **http://127.0.0.1:5000** — open it in your browser.

### (Optional) Retraining the Model

If you want to retrain the model on the provided dataset:

```bash
python train_model.py
```

This will regenerate `model/disease_model.pkl`, `model/symptom_columns.pkl`, and `model/disease_classes.pkl`, and print accuracy, precision, recall, F1-score, and a confusion matrix.

---

## 🔗 API Endpoints

| Method | Route        | Description                                      |
|--------|--------------|---------------------------------------------------|
| GET    | `/`          | Renders the home page with the symptom input form |
| POST   | `/predict`   | Accepts form data, returns the prediction results page |
| GET    | `/symptoms`  | Returns a JSON list of all valid symptom names     |

---

## 📊 Dataset

- **Training.csv / Testing.csv** — 4,920 records across 41 disease classes and 132 binary symptom features, used to train and evaluate the Random Forest model.
- **MasterData/** — supplementary reference tables mapping each disease to a description and precautions, and each symptom to a severity weight, used to enrich the prediction output.

---


> ⚠️ **Disclaimer:** This project is for educational and demonstration purposes only. It is **not** a substitute for professional medical diagnosis or advice. Always consult a qualified healthcare provider for medical concerns.
