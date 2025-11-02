from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

# -------------------------
# 🔑 Configure your API key
# -------------------------
genai.configure(api_key="AIzaSyBOzAsgtoFpXeDlHIsBsa_Cr1IyHmHfXiU")

# Initialize Flask app
app = Flask(__name__)

# Select Gemini model
MODEL_NAME = "models/gemini-2.5-flash"

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    try:
        user_input = request.json.get("message")
        model = genai.GenerativeModel(MODEL_NAME)
        response = model.generate_content(user_input)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"response": f"⚠️ Error: {str(e)}"})

if __name__ == "__main__":
    app.run(debug=True)
