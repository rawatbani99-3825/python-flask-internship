from flask import Flask, render_template, request
app=Flask(__name__)
def calc(num1, num2, operator):
    if operator=="+":
        return num1+num2
    elif operator=="-":
        return num1-num2
    elif operator=="*":
        return num1*num2
    elif operator=="/":
        if num2==0:
            return "error"
        else:
            return num1/num2
    elif operator=="%":
        return num1%num2
       
@app.route("/", methods=["GET", "POST"])
def home():
    result=""
    a=""
    b=""
    if request.method=="POST":
        a=request.form["input1"]
        a=float(a)
        b=request.form["input2"]
        b=float(b)
        o=request.form["function"]
        result=calc(a,b,o)
    return render_template("index.html",result=result,a=a,b=b)
if __name__=="__main__":
    app.run(debug=True)





      