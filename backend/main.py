from flask import  Flask, request, jsonify, render_template
from flask_cors import CORS
from Taschenrechner import termrechner

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/calculate", methods=["POST"])
def calculate():

    data = request.get_json()
    term = data["term"]

    try:
        ergebnis = termrechner(term)

        if ergebnis is None:
            raise ValueError()

        return jsonify({"result": ergebnis})

    except (ValueError, IndexError, ZeroDivisionError):
        return jsonify({"error": "Ungültiger Term"}), 400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)