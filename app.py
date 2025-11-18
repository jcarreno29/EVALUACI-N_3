from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1')
def ejercicio1():
    return render_template('ejercicio1.html')


@app.route('/ejercicio2')
def ejercicio2():
    return render_template('ejercicio2.html')


@app.route('/procesar_ejercicio1', methods=['POST'])
def procesar_ejercicio1():
    try:

        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])


        if not (10 <= nota1 <= 70) or not (10 <= nota2 <= 70) or not (10 <= nota3 <= 70):
            return "Error: Las notas deben estar entre 10 y 70"

        if not (0 <= asistencia <= 100):
            return "Error: La asistencia debe estar entre 0 y 100"


        promedio = (nota1 + nota2 + nota3) / 3


        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

        return render_template('resultado1.html',
                               promedio=round(promedio, 1),
                               estado=estado,
                               asistencia=asistencia)

    except ValueError:
        return "Error: Por favor ingresa valores numéricos válidos"


@app.route('/procesar_ejercicio2', methods=['POST'])
def procesar_ejercicio2():
    try:

        nombre1 = request.form['nombre1'].strip()
        nombre2 = request.form['nombre2'].strip()
        nombre3 = request.form['nombre3'].strip()


        if not nombre1 or not nombre2 or not nombre3:
            return "Error: Todos los nombres deben ser ingresados"

        nombres = [nombre1, nombre2, nombre3]
        nombre_mas_largo = max(nombres, key=len)
        cantidad_caracteres = len(nombre_mas_largo)

        return render_template('resultado2.html',
                               nombre_mas_largo=nombre_mas_largo,
                               cantidad_caracteres=cantidad_caracteres,
                               todos_nombres=nombres)

    except Exception as e:
        return f"Error: {str(e)}"


if __name__ == '__main__':
    app.run(debug=True)