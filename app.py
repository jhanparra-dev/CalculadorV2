from flask import Flask, render_template, request



app = Flask(__name__)


@app.route("/")
def home():
    return render_template("inicio.html")


@app.route("/calculadora")
def calculadora():
    return render_template("calculadora.html")


@app.route("/calcular", methods=["POST"])
def calcular():
    if request.method == "POST":
        if not request.form.get("num1") or not request.form.get("num2"):
            return render_template("calculadora.html", resultado="Error: ambos números son requeridos")
    num1 = request.form.get("num1", type=float)
    num2 = request.form.get("num2", type=float)
    oper = request.form.get("operacion")
    resultado = None
    if oper == "suma":
        resultado = num1 + num2
    elif oper == "resta":
        resultado = num1 - num2
    elif oper == "multiplicacion":
        resultado = num1 * num2
    elif oper == "division":
        # evitar división por cero
        resultado = num1 / num2 if num2 != 0 else "Error: división por cero"
    return render_template("calculadora.html", resultado=resultado)


@app.route("/calculadora/suma", methods=["GET", "POST"])
def suma():
    # página dedicada sólo a suma, conserva compatibilidad
    if request.method == "POST":
        num1 = request.form.get("num1", type=float)
        num2 = request.form.get("num2", type=float)
        resultado = num1 + num2
        return render_template("suma.html", resultado=resultado)
    return render_template("suma.html")




@app.route("/resta")
def ruta_resta():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    resultado=a-b
    return f"La resta de los números {a} y {b} es: {resultado}, pulsa para volver <a href='/'>Home</a> "

@app.route("/multiplicacion")
def ruta_multiplicacion():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    resultado=a*b
    return f"La multiplicación de los números {a} y {b} es: {resultado},pulsa para volver <a href='/'>Home</a> "

@app.route("/division")
def ruta_division():
    a = request.args.get("a", type=float)
    b = request.args.get("b", type=float)
    resultado=a//b
    return f"La división de los números {a} y {b} es: {resultado}, pulsa para volver <a href='/'>Home</a>"

@app.route("/random")
def ruta_random():
    import random
    resultado=random.randint(1,100)
    return f"El número aleatorio generado es: {resultado}, pulsa para volver <a href='/'>Home</a>" 

























if __name__ == "__main__":
    app.run(debug=True)