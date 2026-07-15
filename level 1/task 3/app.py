from flask import Flask, render_template, request
import re
app=Flask(__name__)
pattern = r"^[a-zA-Z0-9]+@[a-zA-Z]+\.[a-zA-Z]+$"
def mail(email):
    result=re.match(pattern,email)
    if result:
        return "valid"
    else:
        return "invalid"
@app.route("/", methods=["GET", "POST"])

def home():
    answer=""
    txt=""
    if request.method=="POST":
        txt=request.form["input"]
        answer=mail(txt)
    return render_template("index.html", answer=answer, txt=txt)
if __name__=="__main__":
        app.run(debug=True)


    