from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')
    
    
@app.route("/page1")
def pag1():
    return render_template('page1.html')



@app.route("/page2")
def pag2():
    return render_template('page2.html')




@app.route("/page3")
def pag3():
    return render_template('page3.html')



@app.route("/page4")
def pag4():
    return render_template('page4.html')



if __name__ == "__main__":
    app.run(debug=True)