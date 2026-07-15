from flask import Flask, request, render_template
app=Flask(__name__)
def palindrome(string):
    s=string.lower().replace(" ","")
    result=s[::-1]
    if result==s:
        return "palindrome"
    else:
        return "not a palindrome"
@app.route("/", methods=["GET","POST"])
def home():
    answer=""
    txt=""
    if request.method=="POST":
        txt=request.form["input"]
        answer=palindrome(txt)
    return render_template("index.html", answer=answer, txt=txt)
if __name__=="__main__":
    app.run(debug=True) 
