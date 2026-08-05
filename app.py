from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, flash, session
import sqlite3
from base_datos import crear_tablas, conectar

app = Flask(__name__)
app.config["SECRET_KEY"] = "cambiar_por_una_clave_segura"

ADMIN_USER = "admin"
ADMIN_PASS = "admin123"

crear_tablas()

@app.route("/")
def home():
    return render_template("index.html")


@app.route('/index.html')
def index():
    return render_template('index.html')

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("admin_logged_in"):
            flash("Inicie sesión como administrador para ver esta página.", "error")
            return redirect(url_for("login"))
        return f(*args, **kwargs)
    return decorated_function


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("admin_logged_in"):
        return redirect(url_for("admin_clients"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if username == ADMIN_USER and password == ADMIN_PASS:
            session["admin_logged_in"] = True
            flash("Bienvenido al panel de administrador.", "success")
            return redirect(url_for("admin_clients"))
        flash("Usuario o contraseña incorrectos.", "error")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.pop("admin_logged_in", None)
    flash("Sesión cerrada correctamente.", "success")
    return redirect(url_for("home"))


@app.route("/book", methods=["GET", "POST"])
def book():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        telefono = request.form.get("telefono", "").strip()
        fecha = request.form.get("fecha", "").strip()
        hora = request.form.get("hora", "").strip()
        servicio = request.form.get("servicio", "").strip()
        precio_texto = request.form.get("precio", "").strip()

        if not nombre:
            flash("El nombre es obligatorio.", "error")
        elif not telefono:
            flash("El teléfono es obligatorio.", "error")
        elif not fecha:
            flash("La fecha es obligatoria.", "error")
        elif not hora:
            flash("La hora es obligatoria.", "error")
        elif not servicio:
            flash("El servicio es obligatorio.", "error")
        elif not precio_texto:
            flash("El precio es obligatorio.", "error")
        else:
            try:
                precio = float(precio_texto)
            except ValueError:
                flash("El precio debe ser un número válido.", "error")
                return redirect(url_for("book"))

            conexion = conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "SELECT id FROM clientes WHERE telefono = ? OR nombre = ? LIMIT 1",
                (telefono, nombre)
            )
            row = cursor.fetchone()
            cliente_id = row[0] if row else None
            cursor.execute(
                "INSERT INTO citas (cliente, cliente_id, telefono, fecha, hora, servicio, precio) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (nombre, cliente_id, telefono, fecha, hora, servicio, precio)
            )
            conexion.commit()
            conexion.close()
            flash("Tu cita fue solicitada correctamente.", "success")
            return redirect(url_for("book"))

    return render_template("book.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        telefono = request.form.get("telefono", "").strip()
        direccion = request.form.get("direccion", "").strip()

        if not nombre:
            flash("El nombre es obligatorio", "error")
        elif not telefono:
            flash("El teléfono es obligatorio", "error")
        else:
            conexion = conectar()
            cursor = conexion.cursor()
            cursor.execute(
                "SELECT id FROM clientes WHERE telefono = ? LIMIT 1",
                (telefono,)
            )
            existe = cursor.fetchone()
            if existe:
                flash("Ya existe un cliente registrado con ese teléfono.", "error")
            else:
                cursor.execute(
                    "INSERT INTO clientes (nombre, telefono, direccion) VALUES (?, ?, ?)",
                    (nombre, telefono, direccion)
                )
                conexion.commit()
                flash("Gracias por registrarte. Tu registro ha sido recibido.", "success")
            conexion.close()
            return redirect(url_for("register"))

    return render_template("register.html")

@app.route("/admin/clients")
@admin_required
def admin_clients():
    conexion = conectar()
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, telefono, direccion FROM clientes ORDER BY id DESC")
    clientes = cursor.fetchall()
    conexion.close()

    return render_template("admin_clients.html", clientes=clientes)


@app.route("/admin/clients/edit/<int:client_id>", methods=["GET", "POST"])
@admin_required
def admin_edit_client(client_id):
    conexion = conectar()
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre, telefono, direccion FROM clientes WHERE id = ?", (client_id,))
    cliente = cursor.fetchone()

    if not cliente:
        conexion.close()
        flash("Cliente no encontrado.", "error")
        return redirect(url_for("admin_clients"))

    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        telefono = request.form.get("telefono", "").strip()
        direccion = request.form.get("direccion", "").strip()

        if not nombre:
            flash("El nombre es obligatorio.", "error")
        elif not telefono:
            flash("El teléfono es obligatorio.", "error")
        else:
            cursor.execute(
                "UPDATE clientes SET nombre = ?, telefono = ?, direccion = ? WHERE id = ?",
                (nombre, telefono, direccion, client_id)
            )
            conexion.commit()
            conexion.close()
            flash("Cliente actualizado correctamente.", "success")
            return redirect(url_for("admin_clients"))

    conexion.close()
    return render_template("admin_edit_client.html", cliente=cliente)


@app.route("/admin/clients/delete/<int:client_id>", methods=["POST"])
@admin_required
def admin_delete_client(client_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = ?", (client_id,))
    conexion.commit()
    conexion.close()
    flash("Cliente eliminado correctamente.", "success")
    return redirect(url_for("admin_clients"))


@app.route("/admin/appointments")
@admin_required
def admin_appointments():
    fecha = request.args.get("fecha", "")
    conexion = conectar()
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()

    if fecha:
        cursor.execute(
            "SELECT id, cliente, telefono, fecha, hora, servicio, precio FROM citas WHERE fecha = ? ORDER BY hora", 
            (fecha,)
        )
    else:
        cursor.execute(
            "SELECT id, cliente, telefono, fecha, hora, servicio, precio FROM citas ORDER BY fecha, hora"
        )

    citas = cursor.fetchall()
    conexion.close()

    return render_template("admin_appointments.html", citas=citas, fecha=fecha)


@app.route("/appointments")
def public_appointments():
    fecha = request.args.get("fecha", "")
    conexion = conectar()
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()

    if fecha:
        cursor.execute(
            "SELECT id, cliente, telefono, fecha, hora, servicio, precio FROM citas WHERE fecha = ? ORDER BY hora", 
            (fecha,)
        )
    else:
        cursor.execute(
            "SELECT id, cliente, telefono, fecha, hora, servicio, precio FROM citas ORDER BY fecha, hora"
        )

    citas = cursor.fetchall()
    conexion.close()

    return render_template("public_appointments.html", citas=citas, fecha=fecha)


@app.route("/admin/appointments/edit/<int:appointment_id>", methods=["GET", "POST"])
@admin_required
def admin_edit_appointment(appointment_id):
    conexion = conectar()
    conexion.row_factory = sqlite3.Row
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT id, cliente, telefono, fecha, hora, servicio, precio FROM citas WHERE id = ?",
        (appointment_id,)
    )
    cita = cursor.fetchone()

    if not cita:
        conexion.close()
        flash("Cita no encontrada.", "error")
        return redirect(url_for("admin_appointments"))

    if request.method == "POST":
        cliente = request.form.get("cliente", "").strip()
        telefono = request.form.get("telefono", "").strip()
        fecha = request.form.get("fecha", "").strip()
        hora = request.form.get("hora", "").strip()
        servicio = request.form.get("servicio", "").strip()
        precio_texto = request.form.get("precio", "").strip()

        if not cliente:
            flash("El nombre del cliente es obligatorio.", "error")
        elif not telefono:
            flash("El teléfono es obligatorio.", "error")
        elif not fecha:
            flash("La fecha es obligatoria.", "error")
        elif not hora:
            flash("La hora es obligatoria.", "error")
        elif not servicio:
            flash("El servicio es obligatorio.", "error")
        elif not precio_texto:
            flash("El precio es obligatorio.", "error")
        else:
            try:
                precio = float(precio_texto)
            except ValueError:
                flash("El precio debe ser un número válido.", "error")
                return redirect(url_for("admin_edit_appointment", appointment_id=appointment_id))

            cursor.execute(
                "SELECT id FROM clientes WHERE telefono = ? LIMIT 1",
                (telefono,)
            )
            row = cursor.fetchone()
            cliente_id = row[0] if row else None
            cursor.execute(
                "UPDATE citas SET cliente = ?, cliente_id = ?, telefono = ?, fecha = ?, hora = ?, servicio = ?, precio = ? WHERE id = ?",
                (cliente, cliente_id, telefono, fecha, hora, servicio, precio, appointment_id)
            )
            conexion.commit()
            conexion.close()
            flash("Cita actualizada correctamente.", "success")
            return redirect(url_for("admin_appointments"))

    conexion.close()
    return render_template("admin_edit_appointment.html", cita=cita)


@app.route("/admin/appointments/delete/<int:appointment_id>", methods=["POST"])
@admin_required
def admin_delete_appointment(appointment_id):
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM citas WHERE id = ?", (appointment_id,))
    conexion.commit()
    conexion.close()
    flash("Cita eliminada correctamente.", "success")
    return redirect(url_for("admin_appointments"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
