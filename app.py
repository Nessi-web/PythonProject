#app.py

from flask import Flask, render_template, request  #Importamos Flask y render_template

#Inicializa la aplicación Flask
app = Flask(__name__)
#Activa la depuración (debug=True)
app.debug = True


#Definicion de la ruta raiz
@app.route('/')
def index():
    #Renderiza la plantilla para el menu principal (index.html)
    return render_template('index.html')


#Definicion de la ruta para el Ejercicio 1
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None

    if request.method == 'POST':
        #Recoger los datos del formulario
        try:
            #Recoge las notas
            nota1 = int(request.form['nota1'])
            nota2 = int(request.form['nota2'])
            nota3 = int(request.form['nota3'])
            asistencia = int(request.form['asistencia'])

            #Ppromedio
            promedio = (nota1 + nota2 + nota3) / 3

            #Evaluar la condicion
            #Condicion: Promedio >= 40 y Asistencia >= 75
            if promedio >= 40 and asistencia >= 75:
                estado = "aprobado"
            else:
                estado = "reprobado"

        except (ValueError, KeyError):
            # try-catch para datos invalidos
            estado = "error: ingrese solo numeros validos."

    #Envia los resultados al HTML
    return render_template('ejercicio1.html', promedio=promedio, estado=estado)


#Definicion de la ruta para el Ejercicio 2
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_mas_largo = None
    cantidad_caracteres = None

    if request.method == 'POST':
        #Recoger los datos del formulario
        try:
            nombre1 = request.form['nombre1']
            nombre2 = request.form['nombre2']
            nombre3 = request.form['nombre3']

            #Coloca los nombres en una lista para facilitar la comparacion
            nombres = [nombre1, nombre2, nombre3]

            nombre_mas_largo = nombres[0].strip()

            #Iterar para encontrar el mas largo
            for nombre in nombres:
                if len(nombre.strip()) > len(nombre_mas_largo):
                    nombre_mas_largo = nombre.strip()

            #Obtener el nombre mas largo
            cantidad_caracteres = len(nombre_mas_largo)

        except KeyError:
            #Manejo de error si falta algun dato
            nombre_mas_largo = "error: no se ingresaron todos los nombres."
            cantidad_caracteres = 0

    #Envia los resultados al HTML
    return render_template('ejercicio2.html',
                           nombre_mas_largo=nombre_mas_largo,
                           cantidad_caracteres=cantidad_caracteres)


if __name__ == '__main__':
    app.run()