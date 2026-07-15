import random
from flask import Flask, render_template, request, session

app = Flask(__name__)
app.secret_key = "anything"

def check_guess(guess, secret):
    if guess < secret:
        return "too low"
    elif guess > secret:
        return "too high"
    else:
        return "correct"

@app.route("/", methods=["GET", "POST"])
def home():
    if "secret" not in session:
        session["secret"] = random.randint(1, 100)

    message = ""
    if request.method == "POST":
        guess = int(request.form["guess"])
        secret = session["secret"]
        message = check_guess(guess, secret)
        if message == "correct":
            session.pop("secret")

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)