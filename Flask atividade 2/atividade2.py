from flask import Flask

app = Flask(__name__)

@app.route("/")
def atividade():
    return '''
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <title>Currículo</title>
    </head>
    <body>
        <h1>Currículo</h1>
        <h2>Informações pessoais</h2>
        <ul>
            <li><strong>Nome-</strong> Eduardo Santos</li>
            <li><strong>Email-</strong> sxntosdudu@gmail.com</li>
            <li><strong>Telefone-</strong> (11)999999900 </li>
        </ul>

        <h2>Habilidades</h2>
        <h3>Hard Skills</h3>
        <ul>
            <li>Html</li>
            <li>Css</li>
            <li>C#</li>
            <li>JavaScript</li>
            <li>Kotlin</li>
            <li>Dart</li>
            <li>Python</li>
            <li>MySQL</li>
        </ul>
          
        <h3>Soft Skills</h3>
        <ul>
            <li>Boa comunicação</li>
        </ul>

        

    </body>
    '''


if __name__ == "__main__":
    app.run(debug=True)