import os
import joblib
import pandas as pd

from flask import Flask, render_template, request


app = Flask(__name__)


# -----------------------------
# Project root
# -----------------------------

ROOT_DIR = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__)) )


# -----------------------------
# Load preprocessor
# -----------------------------

preprocessor_path = os.path.join(
    ROOT_DIR,
    "artifacts",
    "preprocessor",
    "preprocessor.pkl"
)

preprocessor = joblib.load(preprocessor_path)


# -----------------------------
# Load trained model
# -----------------------------

model_path = os.path.join(
    ROOT_DIR,
    "artifacts",
    "models",
    "linear_regression_model.pkl"
)

model = joblib.load(model_path)


print("Model and preprocessor loaded successfully")


# -----------------------------
# Home page
# -----------------------------

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# -----------------------------
# Prediction
# -----------------------------

@app.route("/predict", methods=["POST"])
def predict():

    try:

        # Get input from HTML form

        input_data = pd.DataFrame({

            "gender": [
                request.form["gender"]
            ],

            "race/ethnicity": [
                request.form["race/ethnicity"]
            ],

            "parental level of education": [
                request.form["parental level of education"]
            ],

            "lunch": [
                request.form["lunch"]
            ],

            "test preparation course": [
                request.form["test preparation course"]
            ],

            # Required because existing preprocessor
            # was trained with remainder="passthrough"
            "average_score": [
                80
            ]

        })


        # Transform input

        transformed_input = preprocessor.transform(
            input_data
        )


        # Remove dummy average_score column
        # Model was trained without this column

        transformed_input = transformed_input[:, :-1]


        # Prediction

        prediction = model.predict(
            transformed_input
        )


        result = round(
            float(prediction[0]),
            2
        )


        return render_template(
            "index.html",
            prediction=result
        )


    except Exception as e:

        return render_template(
            "index.html",
            prediction=f"Error: {str(e)}"
        )


# -----------------------------
# Run app
# -----------------------------

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )