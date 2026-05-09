from flask import Flask, render_template, request, jsonify
from google import genai

app = Flask(__name__)

import os
from dotenv import load_dotenv

load_dotenv()

# Get Gemini API key from environment variables
API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Client
client = genai.Client(api_key=API_KEY)


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Analyze Code Route
@app.route("/analyze", methods=["POST"])
def analyze():

    code = request.form.get("code")
    language = request.form.get("language")

    prompt = f"""
    You are an expert programmer.

    Find bugs, syntax errors, logic errors, and security issues
    in the following {language} code.

    Give:
    1. Errors found
    2. Explanation
    3. Corrected code

    Code:
    {code}
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        result = response.text

    except Exception as e:
        result = f"Error: {str(e)}"

    return jsonify({"result": result})


# Run Flask App
if __name__ == "__main__":
    app.run(debug=True)
