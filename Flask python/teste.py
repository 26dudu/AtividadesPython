from flask import Flask

app = Flask(__name__)

@app.route("/")
def atividade():
    return "Hello"
    
@app.route("/decorator")
def menu():
    return '''
    O que é um Decoretor: Os decoradores permitem adicionar comportamentos extras a uma função, sem alterar o código da função. Um decorador é uma função que recebe outra função como entrada e retorna uma nova função.<br>

    Ela server  para adicionar novas funcionalidades ou alterar o comportamento de funções ou classes já existentes, sem precisar modificar o código original delas<br>


    Ele é utilizado no flask: como funções que modificam o comportamento de outras. O mais famoso é o @app.route(). Eles são usados para mapear URLs do seu site/API para funções Python específicas e gerenciar o ciclo de requisição.<br>

        '''

if __name__ == "__main__":
    app.run(debug=True)