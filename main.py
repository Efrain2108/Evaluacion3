from flask import  Flask, render_template , request

app = Flask(__name__)

@app.route('/')
def inicio():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def formulario_ejercicio1():

    promedio = None
    estado = None


    if request.method == 'POST':

        nota1 = int(request.form['nota1'])
        nota2 = int(request.form['nota2'])
        nota3 = int(request.form['nota3'])
        asistencia = int(request.form['asistencia'])


        promedio_calc = (nota1 + nota2 + nota3) / 3
        promedio = round(promedio_calc)

        if asistencia >= 75 and promedio >= 40:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

    return render_template('ejercicio1.html', promedio=promedio, estado=estado)
@app.route('/ejercicio2', methods=['GET','POST'])
def nombres():
    nombre_mas_largo= None
    cantidad_caracteres= None

    if request.method == 'POST':
        nombre1 = str(request.form['nombre1'])
        nombre2 = str(request.form['nombre2'])
        nombre3 = str(request.form['nombre3'])
        nombres = [nombre1, nombre2,nombre3]

        nombre_mas_largo = max(nombres, key=len)
        cantidad_caracteres= len(nombre_mas_largo)
    return render_template('ejercicio2.html',nombre_mas_largo=nombre_mas_largo,
                           cantidad_caracteres=cantidad_caracteres)

if __name__ == '__main__':
    app.run()