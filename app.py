from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)

# Load trained model
with open("model.pkl", "rb") as file:
    model = pickle.load(file)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    error = None

    if request.method == "POST":
        try:
            hours = float(request.form["hours"])

            if hours <= 12 and hours >= 0:
                result = model.predict(np.array([[hours]]))
                prediction = round(float(result[0][0]), 2)
            else:
                error = "Please enter hours between 0 and 12"

        except:
            error = "Invalid input! Please enter a number."

    return render_template("index.html", prediction=prediction, error=error)

if __name__ == "__main__":
    app.run(debug=True)
