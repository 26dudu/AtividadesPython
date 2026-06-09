import math
from flask import render_template, request
 
 
def calcular():
    num1 = float(request.form["num1"])
    operacao = request.form["operacao"]
 
    if operacao == "sqrt":
        if num1 < 0:
            etapas = f"Não existe raiz real de {num1}."
            resultados = "Erro: número negativo"
        else:
            resultados = math.sqrt(num1)
            etapas = f"√{num1} = {resultados}"
 
    elif operacao == "log":
        if num1 <= 0:
            etapas = f"Não existe logaritmo de {num1}"
            resultados = "Erro: número não positivo"
        else:
            num2_valor = request.form.get("num2", "").strip()
            if num2_valor:
                base = float(num2_valor)
                if base <= 0 or base == 1:
                    etapas = f"Base {base} é inválida para logaritmo"
                    resultados = "Erro: base inválida"
                else:
                    resultados = math.log(num1, base)
                    etapas = f"log_{base}({num1}) = {resultados}"
            else:
                resultados = math.log(num1)
                etapas = f"ln({num1}) = {resultados}"
 
    elif operacao == "bhaskara":
        num2_valor = request.form.get("num2", "").strip()
        num3_valor = request.form.get("num3", "").strip()
 
        if not num2_valor or not num3_valor:
            return render_template("calculadora.html",etapas="Informe os três coeficientes a, b e c.",
    resultados="")
        a = num1
        b = float(num2_valor)
        c = float(num3_valor)
        delta = b ** 2 - 4 * a * c
        etapas = f"a={a}, b={b}, c={c} | Δ = {b}² - 4x{a}x{c} = {delta}"
 
        if delta < 0:
            resultados = "Sem raízes reais (Δ < 0)"
        elif delta == 0:
            x = -b / (2 * a)
            resultados = f"x = {x:.4f} (raiz dupla)"
        else:
            x1 = (-b + math.sqrt(delta)) / (2 * a)
            x2 = (-b - math.sqrt(delta)) / (2 * a)
            resultados = f"x1 = {x1:.4f}  |  x2 = {x2:.4f}"
 
    else:
        num2_valor = request.form.get("num2", "").strip()
 
        if not num2_valor:
            return render_template("calculadora.html",etapas="Informe o segundo número para esta operação.",
    resultados="")
        num2 = float(num2_valor)
 
        if operacao == "+":
            resultados = num1 + num2
            etapas = f"{num1} + {num2} = {resultados}"
 
        elif operacao == "-":
            resultados = num1 - num2
            etapas = f"{num1} - {num2} = {resultados}"
 
        elif operacao == "*":
            resultados = num1 * num2
            etapas = f"{num1} x {num2} = {resultados}"
 
        elif operacao == "/":
            if num2 == 0:
                etapas = f"Não é possível dividir {num1} por zero."
                resultados = "Erro: divisão por zero"
            else:
                resultados = num1 / num2
                etapas = f"{num1} ÷ {num2} = {resultados}"
 
        elif operacao == "**":
            resultados = num1 ** num2
            etapas = f"{num1} ^ {num2} = {resultados}"
 
        else:
            etapas = "Operação não reconhecida"
            resultados = "Operação inválida"
 
    return render_template("calculadora.html", etapas=etapas, resultados=resultados)