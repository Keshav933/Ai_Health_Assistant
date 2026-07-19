
import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay,
    precision_score,
    recall_score,
    f1_score
)

import matplotlib.pyplot as plt


# Load Datasets


print("Loading datasets...")

train_df = pd.read_csv("Data/Training.csv")
test_df = pd.read_csv("Data/Testing.csv")

print("Training Dataset Shape :", train_df.shape)
print("Testing Dataset Shape  :", test_df.shape)


# Check Missing Values

print("\nChecking missing values...")

print("Training Missing Values :", train_df.isnull().sum().sum())
print("Testing Missing Values  :", test_df.isnull().sum().sum())


# Separate Features and Labels

X_train = train_df.drop("prognosis", axis=1)
y_train = train_df["prognosis"]

X_test = test_df.drop("prognosis", axis=1)
y_test = test_df["prognosis"]

print("\nTotal Symptoms :", len(X_train.columns))
print("Total Diseases :", y_train.nunique())


# Train Model

print("\nTraining Random Forest Model...")

model = RandomForestClassifier(
    n_estimators=200,
    random_state=42
)

model.fit(X_train, y_train)

# Training Accuracy

train_pred = model.predict(X_train)

train_accuracy = accuracy_score(
    y_train,
    train_pred
)

print(f"\nTraining Accuracy : {train_accuracy*100:.2f}%")

print("Model Training Completed Successfully!")


# Evaluate Model

print("\nEvaluating Model...")

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

print(f"\nTesting Accuracy : {accuracy*100:.2f}%")

print("\nClassification Report:\n")

print(classification_report(y_test, y_pred))

precision = precision_score(
    y_test,
    y_pred,
    average="weighted"
)

recall = recall_score(
    y_test,
    y_pred,
    average="weighted"
)

f1 = f1_score(
    y_test,
    y_pred,
    average="weighted"
)

print("\nModel Metrics")
print("--------------------------")

print(f"Precision : {precision*100:.2f}%")

print(f"Recall    : {recall*100:.2f}%")

print(f"F1 Score  : {f1*100:.2f}%")




print("\nGenerating Confusion Matrix...")

cm = confusion_matrix(
    y_test,
    y_pred
)

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=model.classes_
)

disp.plot(
    cmap="Blues",
    xticks_rotation=90
)

plt.tight_layout()

plt.show()



difference = train_accuracy - accuracy

print("\nModel Analysis")

print("--------------------------")

print(f"Training Accuracy : {train_accuracy*100:.2f}%")

print(f"Testing Accuracy  : {accuracy*100:.2f}%")

print(f"Difference        : {difference*100:.2f}%")

if difference < 0.02:

    print("Excellent Generalization")

elif difference < 0.05:

    print("Good Model")

else:

    print("Possible Overfitting")


# Create Model Folder

os.makedirs("model", exist_ok=True)


# Save Model

joblib.dump(model, "model/disease_model.pkl")

print("\nSaved Model : model/disease_model.pkl")


# Save Symptom Columns


joblib.dump(list(X_train.columns), "model/symptom_columns.pkl")

print("Saved Symptom Columns")


# Save Disease Names


joblib.dump(sorted(y_train.unique()), "model/disease_classes.pkl")

print("Saved Disease Classes")



# Feature Importance

importance = pd.DataFrame({
    "Symptom": X_train.columns,
    "Importance": model.feature_importances_
})

importance = importance.sort_values(
    by="Importance",
    ascending=False
)

print("\nTop 20 Important Symptoms\n")

print(importance.head(20))


# Finished


print("\n" + "=" * 60)
print("Model Training Completed Successfully!")
print("=" * 60)

print("\nSaved Files:")

print("✓ model/disease_model.pkl")
print("✓ model/symptom_columns.pkl")
print("✓ model/disease_classes.pkl")