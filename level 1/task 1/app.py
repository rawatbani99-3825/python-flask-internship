from flask import Flask,render_template,request
app=Flask(__name__)
def reverse(string):
    return string[::-1]
@app.route("/", methods=["GET", "POST"])
def home():
    result=""
    if request.method=="POST":
        txt=request.form("input")
        result=reverse(txt)
    return render_template("index.html", result=result)
if __name__=="__main__":
    app.run(debug=True)

        
    


