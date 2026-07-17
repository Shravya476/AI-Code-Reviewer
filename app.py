from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

# Load .env file
load_dotenv()

from services.gemini_service import review_code

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/review", methods=["POST"])
def review():

    data = request.get_json()

    code = data.get("code", "")

    result = review_code(code)

    return jsonify({
        "result": result
    })

if __name__ == "__main__":
    app.run(debug=True)