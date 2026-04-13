import joblib
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)

# Load trained model
model = joblib.load("house_price_model.pkl")


# Format number in Indian currency style
def format_inr(number):
    number = int(number)
    s = str(number)
    last_three = s[-3:]
    remaining = s[:-3]

    if remaining:
        remaining = remaining[::-1]
        groups = [remaining[i:i+2] for i in range(0, len(remaining), 2)]
        remaining = ",".join(groups)[::-1]
        return remaining + "," + last_three
    else:
        return last_three


# Store latest prediction globally (simple approach)
latest_data = {}


# HOME PAGE
@app.route("/")
def home():
    return render_template("home.html")


# PREDICTION PAGE
@app.route("/prediction")
def prediction():
    return render_template("index.html")


# HANDLE PREDICTION
@app.route("/predict", methods=["POST"])
def predict():
    global latest_data
    try:
        features = [
            float(request.form["OverallQual"]),
            float(request.form["GrLivArea"]),
            float(request.form["GarageCars"]),
            float(request.form["TotalBsmtSF"]),
            float(request.form["1stFlrSF"]),
            float(request.form["FullBath"]),
            float(request.form["TotRmsAbvGrd"]),
            float(request.form["YearBuilt"]),
            float(request.form["LotArea"]),
            float(request.form["Fireplaces"])
        ]

        final_features = np.array([features])
        prediction = model.predict(final_features)

        price_usd_raw = float(round(prediction[0], 2))
        price_usd = "{:,.0f}".format(price_usd_raw)

        # Convert USD → INR
        conversion_rate = 90
        price_inr_raw = round(price_usd_raw * conversion_rate, 2)
        price_inr = format_inr(price_inr_raw)

        # Category classification
        if price_usd_raw < 100000:
            category = "Affordable"
        elif price_usd_raw < 200000:
            category = "Mid-Range"
        else:
            category = "Premium"

        # 🔥 STORE DATA FOR CHARTS
        latest_data = {
            "price": price_usd_raw,
            "area": features[1],
            "garage": features[2],
            "basement": features[3],
            "floor": features[4],
            "bath": features[5],
            "rooms": features[6],
            "year": features[7],
            "lot": features[8],
            "fireplaces": features[9],
            "quality": features[0]
        }

        return render_template(
            "index.html",
            prediction_text_usd=f"Predicted Price (USD): $ {price_usd}",
            prediction_text_inr=f"Predicted Price (INR): ₹ {price_inr}",
            category_text=f"Category: {category}"
        )

    except Exception as e:
        return f"Error: {str(e)}"


# CHARTS PAGE (NOW DYNAMIC 🔥)
@app.route("/charts")
def charts():
    return render_template("charts.html", data=latest_data)


if __name__ == "__main__":
    app.run(debug=True)