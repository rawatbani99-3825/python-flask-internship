from flask import Flask, render_template, request

app = Flask(__name__)

def count_words(text):
    words = text.lower().split()
    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
    return dict(sorted(counts.items()))

@app.route("/", methods=["GET", "POST"])
def home():
    counts = {}
    text = ""
    if request.method == "POST":
        text = request.form["text"]
        counts = count_words(text)
    return render_template("index.html", counts=counts, text=text)

if __name__ == "__main__":
    app.run(debug=True)