from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import os

app = Flask(__name__)

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/ask", methods=["POST"])
def ask():
    user_message = request.json.get("text", "").lower()

    if "kim yaratgan" in user_message or "muallif" in user_message or "creator" in user_message:
        reply = "Meni Asadullo Mirxamidullayev yaratgan! Telegram: @Tillo1Pubg_admin"
    elif "salom" in user_message:
        reply = "Assalomu alaykum! Men Nexus AI man."
    elif "isming nima" in user_message:
        reply = "Mening ismim Nexus AI."
    else:
        response = client.responses.create(
            model="gpt-5.2",
            input=user_message
        )
        reply = response.output_text

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)       )
        reply = response.output_text

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)