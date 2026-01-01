from flask import Flask, request, jsonify
from model import predict_marks

app = Flask(__name__)

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()
    hours = data["hours"]
    marks = predict_marks(hours)
    return jsonify({"predicted_marks": marks})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
