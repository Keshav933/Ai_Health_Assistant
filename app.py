from flask import (
    Flask,
    render_template,
    request,
    redirect,
    flash
)

from predict import (
    predict_disease,
    validate_symptoms
)
from medical_data import (
    get_description,
    get_precautions,
    calculate_severity,
    health_advice
)
import joblib
import re
symptom_list = sorted(
    joblib.load("model/symptom_columns.pkl")
)

app = Flask(__name__)

app.secret_key = "health_chatbot_secret"



@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():

   
    # Read Form Data
   

    name = request.form["name"].strip()

    age = request.form["age"]

    gender = request.form["gender"]

    symptom_text = request.form["symptoms"]

    
    # Validate Name
    

    if not re.fullmatch(r"[A-Za-z ]+", name):

        flash("Name should contain only letters.")

        return redirect("/")

    
    # Validate Age
    

    try:

        age = int(age)

    except ValueError:

        flash("Age must be a valid number.")

        return redirect("/")

    if age < 1 or age > 120:

        flash("Age must be between 1 and 120.")

        return redirect("/")

   
    # Validate Symptoms
    

    symptoms = [

        s.strip().lower()

        for s in symptom_text.split(",")

        if s.strip()

    ]

    if len(symptoms) == 0:

        flash("Please select at least one symptom.")

        return redirect("/")

    
    # Check Invalid Symptoms


    valid, invalid = validate_symptoms(symptoms)

    if len(invalid) > 0:

        flash(
            "Unknown symptoms : "
            + ", ".join(invalid)
        )

        return redirect("/")

   
    # Prediction
   

    disease, confidence, top_predictions = predict_disease(valid)

    description = get_description(disease)

    precautions = get_precautions(disease)

    severity = calculate_severity(valid)

    advice = health_advice(severity)

    return render_template(

        "result.html",

        name=name,

        age=age,

        gender=gender,

        disease=disease,

        confidence=round(confidence,2),

        description=description,

        precautions=precautions,

        severity=severity,

        advice=advice,

        top_predictions=top_predictions

    )


@app.route("/symptoms")
def symptoms():

    return {
        "symptoms": symptom_list
    }


if __name__ == "__main__":
    app.run(debug=True)