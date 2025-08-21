from flask import Flask, render_template, request
from ner_model import NERProcessor

app = Flask(__name__)
ner = NERProcessor()

@app.route("/", methods=["GET", "POST"])
def index():
    entities = []
    text = ""

    if request.method == "POST":
        text = request.form["text"]
        entities = ner.extract_entities(text)

    return render_template("index.html", entities=entities, text=text)

if __name__ == "__main__":
    app.run(debug=True)