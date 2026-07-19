"""
Loads:
1. Disease Description
2. Disease Precautions
3. Symptom Severity
"""

import pandas as pd


# Load CSV Files
try:
    description_df = pd.read_csv("MasterData/symptom_Description.csv")
    precaution_df = pd.read_csv("MasterData/symptom_precaution.csv")
    severity_df = pd.read_csv("MasterData/symptom_severity.csv")

    print("✓ Medical datasets loaded successfully.\n")

except Exception as e:
    print("Error loading datasets:")
    print(e)
    exit()



# Detect Column Names Automatically


description_disease_col = description_df.columns[0]
description_text_col = description_df.columns[1]

precaution_disease_col = precaution_df.columns[0]
precaution_columns = precaution_df.columns[1:]

severity_symptom_col = severity_df.columns[0]
severity_weight_col = severity_df.columns[1]

# Create Severity Dictionary

severity_dict = {}

for _, row in severity_df.iterrows():

    symptom = str(row[severity_symptom_col]).strip().lower()

    try:
        weight = int(row[severity_weight_col])
    except:
        weight = 0

    severity_dict[symptom] = weight



# Get Disease Description


def get_description(disease):

    disease = disease.strip().lower()

    for _, row in description_df.iterrows():

        if str(row[description_disease_col]).strip().lower() == disease:
            return row[description_text_col]

    return "Description not available."



# Get Disease Precautions


def get_precautions(disease):

    disease = disease.strip().lower()

    for _, row in precaution_df.iterrows():

        if str(row[precaution_disease_col]).strip().lower() == disease:

            precautions = []

            for col in precaution_columns:

                value = row[col]

                if pd.notna(value):
                    precautions.append(str(value))

            return precautions

    return []



# Calculate Severity Score


def calculate_severity(symptoms):

    total = 0

    for symptom in symptoms:

        symptom = symptom.strip().lower()

        if symptom in severity_dict:
            total += severity_dict[symptom]

    return total



# Health Recommendation
def health_advice(score):

    if score <= 5:
        return "Low severity. Rest well, stay hydrated, and monitor your symptoms."

    elif score <= 12:
        return "Moderate severity. It is recommended to consult a doctor if symptoms continue."

    elif score <= 20:
        return "High severity. Please consult a doctor as soon as possible."

    else:
        return "Very high severity detected. Seek immediate medical attention."



# Test Module

if __name__ == "__main__":

    disease = "Fungal infection"

    symptoms = [
        "itching",
        "skin_rash"
    ]

    print("=" * 60)
    print("MEDICAL DATA TEST")
    print("=" * 60)

    print("\nDisease")
    print("-----------------------------")
    print(disease)

    print("\nDescription")
    print("-----------------------------")
    print(get_description(disease))

    print("\nPrecautions")
    print("-----------------------------")

    precautions = get_precautions(disease)

    if precautions:

        for i, precaution in enumerate(precautions, start=1):
            print(f"{i}. {precaution}")

    else:
        print("No precautions available.")

    score = calculate_severity(symptoms)

    print("\nSeverity Score")
    print("-----------------------------")
    print(score)

    print("\nHealth Advice")
    print("-----------------------------")
    print(health_advice(score))

    print("\n" + "=" * 60)