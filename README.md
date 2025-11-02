# 🤖 Gemini AI Chatbot (Flask Web App)

A simple yet powerful AI chatbot built using **Google’s Gemini 2.5 Flash model** and **Flask**.
It allows you to chat with Gemini through a clean web interface running locally on your computer.

---

## 🚀 Features

* 🧠 Powered by **Gemini 2.5 Flash** — fast and intelligent AI responses
* 💬 Simple and modern **Flask web chat interface**
* 🧍 Persistent **conversation memory**
* ⚙️ Easy to deploy and modify
* 🌐 Runs locally on **localhost:5000**

---

## 📁 Project Structure

```
ROSE_MARY/
└── CHATBOT/
    ├── app.py
    ├── templates/
    │   └── index.html
    ├── .venv/               (optional, created by Python)
    ├── requirements.txt
    └── README.md
```

---

## ⚙️ Requirements

* Python **3.10+**
* A **Google Gemini API key**
* Packages (install below)

---

## 🧩 Installation & Setup

1. **Clone the repository**

   ```bash
   git clone https://github.com/your-username/CHATBOT.git
   cd CHATBOT
   ```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv .venv
   .venv\Scripts\activate    # on Windows
   source .venv/bin/activate # on macOS/Linux
   ```

3. **Install dependencies**

   ```bash
   pip install flask google-generativeai
   ```

4. **Set your Gemini API Key**

   Open `app.py` and replace:

   ```python
   API_KEY = "AIzaSyBOzAsgtoFpXeDlHIsBsa_Cr1IyHmHfXiU"
   ```

   with your real API key from
   🔗 [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

5. **Run the app**

   ```bash
   python app.py
   ```

6. **Open the chatbot**
   Visit 👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 🧠 Example Conversation

```
You: Hello!
Bot: Hi there 👋 How can I help you today?
```

---

## 📜 Requirements File

Create a `requirements.txt` file with:

```
flask
google-generativeai
```

Then others can simply run:

```bash
pip install -r requirements.txt
```

---

## 🧰 Troubleshooting

* **API key error:** Double-check your Gemini key and ensure it’s valid.
* **Port not opening:** Try visiting `http://localhost:5000/` manually.
* **Python warning:** Safe to ignore; you can upgrade to Python 3.11 later.

---

## 🖋️ Author

**Rose Mary**
Built with ❤️ using Python & Google Gemini AI

---


