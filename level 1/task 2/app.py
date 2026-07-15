from flask import Flask,request,render_template
app=Flask(__name__)
def convert(num,direction):
    if direction=="C_to_F":
        f=(1.8*num)+32
        return f
    elif direction=="F_to_C":
        c=5/9*(num-32)
        return c


@app.route("/", methods=["GET", "POST"])
def home(): 
    result=""
    if request.method=="POST":
        t=request.form["temperature"]
        t=float(t)
        r=request.form["conversion"]  
        result=convert(t,r)
    return render_template("index.html",result=result)
if __name__ == "__main__":  
    app.run(debug=True)   
   


