                                                                        # PROVA API...
from flask import Flask, request, render_template

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")


@app.route(f'/soma/<int:valor1>/<int:valor2>')
def somar (valor1,valor2):
    return f"Sua Soma De  {valor1} + {valor2}  Tem O Resultado De  {valor1 + valor2}"

@app.route('/subtrair/<int:valor1>/<int:valor2>')
def subtrair (valor1,valor2):
    return f"Sua subtração De  {valor1} - {valor2}  Tem O Resultado De  {valor1 - valor2}"

@app.route('/dividie/<int:valor1>/<int:valor2>')
def divisão (valor1,valor2):
    return f"Sua divisão De  {valor1} /  {valor2} Tem O Resultado De  {valor1 / valor2}"

@app.route('/multiplicacão/<int:valor1>/<int:valor2>')
def multiplicacão (valor1,valor2):
    return f"Sua multiplicação De  {valor1} * {valor2}  Tem O Resultado De  {valor1 * valor2}"


if __name__ == "__main__":
    app.run(debug=True)
