import google.generativeai as genai

# ✅ Configure your API key
genai.configure(api_key="AIzaSyBOzAsgtoFpXeDlHIsBsa_Cr1IyHmHfXiU")

# ✅ Use a valid, existing model from your list
model = genai.GenerativeModel("gemini-2.5-flash")  # or "gemini-2.5-pro"

def chatbot_response(user_input):
    try:
        response = model.generate_content(user_input)
        return response.text
    except Exception as e:
        return f"⚠️ Error: {str(e)}"

# 🧠 Test the bot
while True:
    user_input = input("🧍 You: ")
    if user_input.lower() in ["exit", "quit"]:
        break
    print("🤖 Bot:", chatbot_response(user_input))
