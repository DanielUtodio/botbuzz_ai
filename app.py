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

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/dash")
def dash ():
    return render_template("/dashboard/dash")


    if __name__ == "__main__":

        app.run(debug=True, port=4000)
