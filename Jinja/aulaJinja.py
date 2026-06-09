from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    nome = "Lucas Caldas"
    return render_template('questao1.html', nome=nome)


@app.route("/2")
def questao2():
    nome = "Lucas Caldas"
    idade = 16
    return render_template('questao2.html', nome=nome, idade=idade)



@app.route("/3")
def questao3():
    usuario = {"nome": "Ana","email": "ana@email.com"}
    return render_template('questao3.html', usuario=usuario)


@app.route("/4")
def questao4():
    lista = {"Dudu", "Lucas", "Arthur", "Yslan", "Joao", "James"}
    return render_template('questao4.html', listaNome=lista)




@app.route("/5")
def questao5():
    alunos = [
    {"nome": "Felipe", "nota": 8},
    {"nome": "Gabi", "nota": 5},
    {"nome": "Hugo", "nota": 10},   
    {"nome": "Iris", "nota": 2},
    {"nome": "João", "nota": 7}]
    return render_template('questao5.html', alunos = alunos )


if __name__ == "__main__":
    app.run(debug=True)
    
