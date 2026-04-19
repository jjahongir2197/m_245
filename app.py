from flask import Flask, render_template
import random

app = Flask(__name__)

quotes = [
    "Keep going bro 💪",
    "Never give up 🔥",
    "Work hard stay humble 😎",
    "Success needs patience 🚀"
]

@app.route("/")
def quote():
    q = random.choice(quotes)
    return render_template("quote.html", q=q)

if __name__ == "__main__":
    app.run(debug=True)
