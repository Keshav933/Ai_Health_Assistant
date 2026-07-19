import joblib
import numpy as np


# Load Saved Model

model = joblib.load("model/disease_model.pkl")
symptom_columns = joblib.load("model/symptom_columns.pkl")

def validate_symptoms(user_symptoms):

    valid = []
    invalid = []

    for symptom in user_symptoms:

        symptom = symptom.strip().lower()

        if symptom in symptom_columns:
            valid.append(symptom)
        else:
            invalid.append(symptom)

    return valid, invalid


# Prediction Function

def predict_disease(user_symptoms):
    """
    user_symptoms = list of symptoms
    Example:
    ["itching", "skin_rash", "nodal_skin_eruptions"]
    """

    input_vector = np.zeros(len(symptom_columns))

    for symptom in user_symptoms:

        symptom = symptom.strip().lower()

        if symptom in symptom_columns:
            index = symptom_columns.index(symptom)
            input_vector[index] = 1

    # Predict disease
    prediction = model.predict([input_vector])[0]

# Probability for every disease
    probabilities = model.predict_proba([input_vector])[0]

# Confidence of predicted disease
    confidence = max(probabilities) * 100

# Create Top-5 Predictions
    top_predictions = sorted(
        zip(model.classes_, probabilities),
        key=lambda x: x[1],
        reverse=True
    )[:5]

    return prediction, confidence, top_predictions


if __name__ == "__main__":

    symptoms = [
        "itching",
        "skin_rash"
    ]

    disease, confidence, top_predictions = predict_disease(symptoms)

    print("=" * 50)

    print("Predicted Disease")
    print(disease)

    print()

    print(f"Confidence : {confidence:.2f}%")

    print("\nTop Predictions\n")

    for i, (disease, probability) in enumerate(top_predictions, start=1):

        print(f"{i}. {disease} - {probability*100:.2f}%")