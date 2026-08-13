import pickle
from flask import Flask, request, jsonify, render_template



with open ("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("vectorizer.pkl", "rb") as f:
    verctorizer = pickle.load(f)


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")



@app.route("/predict")
def predict():
    text = request.args.get("text")
    text_transformed = verctorizer.transform([text])
    prediction = model.predict(text_transformed)
    if int(prediction[0]) == 0:
        reuslt = " HAM - Not Spam"
    elif int(prediction[0]) == 1:
        reuslt = "SPAM!"
    return render_template("index.html", result = reuslt)
    




print(model)
print(verctorizer)


app.run(host="0.0.0.0", port=10000)
