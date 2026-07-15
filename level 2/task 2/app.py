from flask import Flask, render_template, request

app = Flask(__name__)

def fibonacci(n):
    sequence = []
    a, b = 0, 1
    for i in range(n):
        sequence.append(a)
        a, b = b, a + b
    return sequence

@app.route("/", methods=["GET", "POST"])
def home():
    result = []
    n = ""
    if request.method == "POST":
        n = request.form["terms"]
        result = fibonacci(int(n))
    return render_template("index.html", result=result, n=n)

if __name__ == "__main__":
    app.run(debug=True)