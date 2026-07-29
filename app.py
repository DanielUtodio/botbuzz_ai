from flask import Flask, jsonify, render_template, request
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

model = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=os.getenv("GOOGLE_API_KEY")
)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dash")
def dash ():
    return render_template("/dashboard/dash.html")

@app.route("/chat", methods=['POST'])
def chat():
    data = request.get_json()
    user_message = data.get("message")

    messages = [
        SystemMessage(
            content="You are a helpful AI assistant called BotBuzz AI."
        ),
        HumanMessage(
            content=user_message
        )
    ]

    response = model.invoke(messages)
    print(f"Gemini says: {response.content}")
    return jsonify({
        "data": response.content
    })
  
if __name__ == "__main__":
    app.run(debug=True, port=4000)
