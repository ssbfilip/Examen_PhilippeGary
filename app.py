from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

# Ejercicio 1 - Cálculo de compras:
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    resultado = None
    nombre = edad = cantidad = ""

    if request.method == 'POST':
        # Se obtienen datos del formulario
        nombre = request.form['nombre']
        edad = request.form['edad']
        cantidad = request.form['cantidad']

        # Se transforma a números
        edad_num = int(edad.strip())
        cantidad_num = int(cantidad.strip())

        # Precio por tarro
        precio_unitario = 9000
        total_sin_descuento = precio_unitario * cantidad_num

        # Se calcula el descuento según la edad
        if 18 <= edad_num <= 30:
            descuento = total_sin_descuento * 0.15
        elif edad_num > 30:
            descuento = total_sin_descuento * 0.25
        else:
            descuento = 0

        total_a_pagar = total_sin_descuento - descuento

        # Resultado formateado
        resultado = f"Nombre del cliente: {nombre}<br>" \
                    f"Total sin descuento: ${total_sin_descuento}<br>" \
                    f"El descuento es: ${descuento}<br>" \
                    f"El total a pagar es de: ${total_a_pagar}"

    return render_template('ejercicio1.html', resultado=resultado,
                           nombre=nombre, edad=edad, cantidad=cantidad)


# Ejercicio 2 - Inicio de sesión:
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    resultado = ""
    usuario = ""
    contraseña = ""

    if request.method == 'POST':
        usuario = request.form['usuario']
        contraseña = request.form['contraseña']

        # Validación de usuarios
        if usuario == "juan" and contraseña == "admin":
            resultado = f"Bienvenido administrador {usuario}"
        elif usuario == "pepe" and contraseña == "user":
            resultado = f"Bienvenido usuario {usuario}"
        else:
            resultado = "Usuario o contraseña incorrectos"

    return render_template('ejercicio2.html', resultado=resultado,
                           usuario=usuario, contraseña=contraseña)

if __name__ == '__main__':
    app.run(debug=True)