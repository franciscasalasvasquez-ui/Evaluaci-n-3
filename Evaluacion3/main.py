from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')

@app.route('/ejercicio1', methods=['GET', 'POST'])
def calculoAprobacion():
    if request.method == 'POST':
        nota1 = int(request.form['nota1'])
        nota2 = int(request.form['nota2'])
        nota3 = int(request.form['nota3'])
        asistencia = int(request.form['asistencia'])
        promedio = (nota1+nota2+nota3)/3
        if asistencia >=75 and promedio >=40:
            estado = "APROBADO"
        else:
            estado = ("REPROBADO")
        return render_template('ejercicio1.html',promedio=promedio,estado=estado)

    return render_template('ejercicio1.html')

@app.route('/ejercicio2', methods=['GET', 'POST'])
def calculonombres():
    if request.method == 'POST':
        nombre1 = request.form['nombre1']
        nombre2 = request.form['nombre2']
        nombre3 = request.form['nombre3']
        nombres = [nombre1, nombre2, nombre3]
        resultado = max(nombres, key=len)
        cantidad = len(resultado)
        return render_template('ejercicio2.html', resultado=resultado, cantidad=cantidad)

    return render_template('ejercicio2.html')

if __name__ == '__main__':
    app.run()