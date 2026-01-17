from flask import Flask, render_template, request

app = Flask(__name__)


def predict_yield(nitrogen, phosphorus, potassium, temperature, rainfall):
    nutrient_score = (nitrogen + phosphorus + potassium) * 2
    climate_score = (temperature * 5) + (rainfall * 0.3)
    predicted_yield = nutrient_score + climate_score
    return int(predicted_yield)



def generate_advice(nitrogen, phosphorus, potassium, temperature, rainfall):
    advice = []

    if nitrogen < 50:
        advice.append("Increase Nitrogen fertilizer")
    if phosphorus < 40:
        advice.append("Increase Phosphorus fertilizer")
    if potassium < 40:
        advice.append("Increase Potassium fertilizer")

    if temperature < 20:
        advice.append("Protect crops from cold weather")
    if rainfall < 80:
        advice.append("Provide sufficient irrigation")

    if not advice:
        advice.append("Crop conditions are optimal")

    return advice



@app.route("/", methods=["GET", "POST"])
def index():
    yield_value = None
    advice = []

    if request.method == "POST":
        nitrogen = int(request.form["nitrogen"])
        phosphorus = int(request.form["phosphorus"])
        potassium = int(request.form["potassium"])
        temperature = float(request.form["temperature"])
        rainfall = float(request.form["rainfall"])

        yield_value = predict_yield(
            nitrogen, phosphorus, potassium, temperature, rainfall
        )

        advice = generate_advice(
            nitrogen, phosphorus, potassium, temperature, rainfall
        )

    return render_template(
        "index.html",
        yield_value=yield_value,
        advice=advice
    )



if __name__ == "__main__":
    app.run(debug=True)