from flask import Flask, render_template, request

app = Flask(__name__)

# ---------------------------------------------------------------
# Constantes del programa
# ---------------------------------------------------------------
PRECIO_TARRO = 9000

# Usuarios previamente registrados: usuario -> (contraseña, mensaje)
USUARIOS = {
    "juan": {"clave": "admin", "mensaje": "Bienvenido Administrador juan"},
    "pepe": {"clave": "user", "mensaje": "Bienvenido Usuario pepe"},
}


# ---------------------------------------------------------------
# Funciones auxiliares
# ---------------------------------------------------------------
def obtener_porcentaje_descuento(edad):
    """Devuelve el porcentaje de descuento según la edad."""
    if edad > 30:
        return 25
    if edad >= 18:  # 18 <= edad <= 30
        return 15
    return 0


def calcular_compra(edad, cantidad):
    """Calcula total sin descuento, monto del descuento y total a pagar."""
    total_sin_descuento = PRECIO_TARRO * cantidad
    porcentaje = obtener_porcentaje_descuento(edad)
    descuento = total_sin_descuento * porcentaje / 100
    total_a_pagar = total_sin_descuento - descuento
    return total_sin_descuento, porcentaje, descuento, total_a_pagar


def validar_usuario(nombre, clave):
    """Retorna el mensaje de bienvenida o el mensaje de error."""
    usuario = USUARIOS.get(nombre)
    if usuario is not None and usuario["clave"] == clave:
        return usuario["mensaje"]
    return "Usuario o contraseña incorrectos"


# ---------------------------------------------------------------
# Rutas
# ---------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    resultado = None
    error = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        try:
            edad = int(request.form.get("edad", ""))
            cantidad = int(request.form.get("cantidad", ""))
            if edad < 0 or cantidad < 0:
                raise ValueError
        except ValueError:
            error = "Ingresa una edad y una cantidad de tarros válidas (números enteros positivos)."
        else:
            total, porcentaje, descuento, a_pagar = calcular_compra(edad, cantidad)
            resultado = {
                "nombre": nombre,
                "total": total,
                "porcentaje": porcentaje,
                "descuento": descuento,
                "a_pagar": a_pagar,
            }

    return render_template(
        "ejercicio1.html",
        resultado=resultado,
        error=error,
        datos=request.form,
    )


@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    mensaje = None

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        clave = request.form.get("clave", "")
        mensaje = validar_usuario(nombre, clave)

    return render_template("ejercicio2.html", mensaje=mensaje, datos=request.form)


if __name__ == "__main__":
    app.run(debug=True)
