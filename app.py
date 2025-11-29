
from flask import Flask, request, render_template, jsonify
import pickle
import os

app = Flask(__name__)

MODEL_PATH = "../model/model.pkl"

model = None
if os.path.exists(MODEL_PATH):
    model = pickle.load(open(MODEL_PATH, "rb"))

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    try:
        value = float(request.form["value"])
        prediction = 1

        if model:
            prediction = model.predict([[value]])[0]

        result = "Likely Returned" if prediction == 1 else "Not Likely Returned"
        return render_template("result.html", prediction=result)
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    app.run(debug=True)
