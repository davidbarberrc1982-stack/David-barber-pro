import customtkinter as ctk
from base_datos import conectar


class ClientesFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#222222")

        self.cliente_id = None
        self.build_ui()
        self.cargar_clientes()

    def build_ui(self):
        titulo = ctk.CTkLabel(
            self,
            text="GESTIÓN DE CLIENTES",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(15, 10))

        contenido = ctk.CTkFrame(self, fg_color="#1f1f1f")
        contenido.pack(fill="both", expand=True, padx=20, pady=10)

        formulario = ctk.CTkFrame(contenido, fg_color="#222222")
        formulario.pack(side="left", fill="both", expand=True, padx=(0, 10), pady=5)
        formulario.grid_columnconfigure(1, weight=1)

        lista_panel = ctk.CTkFrame(contenido, fg_color="#222222")
        lista_panel.pack(side="left", fill="both", expand=True, pady=5)

        ctk.CTkLabel(formulario, text="Nombre", anchor="w").grid(row=0, column=0, sticky="w", padx=10, pady=(15, 5))
        self.nombre = ctk.CTkEntry(formulario, width=250)
        self.nombre.grid(row=0, column=1, sticky="ew", padx=10, pady=(15, 5))

        ctk.CTkLabel(formulario, text="Teléfono", anchor="w").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.telefono = ctk.CTkEntry(formulario, width=250)
        self.telefono.grid(row=1, column=1, sticky="ew", padx=10, pady=5)

        ctk.CTkLabel(formulario, text="Dirección", anchor="w").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.direccion = ctk.CTkEntry(formulario, width=250)
        self.direccion.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        boton = ctk.CTkButton(
            formulario,
            text="GUARDAR CLIENTE",
            width=200,
            height=40,
            command=self.guardar_cliente
        )
        boton.grid(row=3, column=0, columnspan=2, pady=(15, 5))

        self.mensaje = ctk.CTkLabel(formulario, text="", text_color="green")
        self.mensaje.grid(row=4, column=0, columnspan=2, pady=(5, 10))

        ctk.CTkLabel(lista_panel, text="Clientes Registrados", font=("Arial", 16, "bold")).pack(pady=(15, 10))
        self.clientes_frame = ctk.CTkScrollableFrame(lista_panel, width=520, height=350)
        self.clientes_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.clientes_frame.grid_columnconfigure(0, weight=1)

    def guardar_cliente(self):
        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()
        direccion = self.direccion.get().strip()

        if not nombre:
            self.mensaje.configure(text="❌ El nombre es obligatorio", text_color="red")
            return

        conexion = conectar()
        cursor = conexion.cursor()

        if self.cliente_id is None:
            cursor.execute(
                "INSERT INTO clientes (nombre, telefono, direccion) VALUES (?, ?, ?)",
                (nombre, telefono, direccion)
            )
            self.mensaje.configure(text="✅ Cliente guardado", text_color="green")
        else:
            cursor.execute(
                "UPDATE clientes SET nombre = ?, telefono = ?, direccion = ? WHERE id = ?",
                (nombre, telefono, direccion, self.cliente_id)
            )
            self.mensaje.configure(text="✅ Cliente actualizado", text_color="green")

        conexion.commit()
        conexion.close()

        self.limpiar_campos()
        self.cargar_clientes()

    def limpiar_campos(self):
        self.nombre.delete(0, "end")
        self.telefono.delete(0, "end")
        self.direccion.delete(0, "end")
        self.cliente_id = None

    def editar_cliente(self, cliente_id, nombre, telefono, direccion):
        self.cliente_id = cliente_id
        self.nombre.delete(0, "end")
        self.telefono.delete(0, "end")
        self.direccion.delete(0, "end")
        self.nombre.insert(0, nombre)
        self.telefono.insert(0, telefono)
        self.direccion.insert(0, direccion)
        self.mensaje.configure(text="✏️ Editando cliente", text_color="yellow")

    def eliminar_cliente(self, cliente_id):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
        conexion.commit()
        conexion.close()
        self.mensaje.configure(text="🗑️ Cliente eliminado", text_color="green")
        self.cargar_clientes()

    def cargar_clientes(self):
        for widget in self.clientes_frame.winfo_children():
            widget.destroy()

        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, telefono, direccion FROM clientes ORDER BY nombre")
        clientes = cursor.fetchall()
        conexion.close()

        if not clientes:
            ctk.CTkLabel(
                self.clientes_frame,
                text="No hay clientes registrados.",
                text_color="gray80"
            ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
            return

        for row_index, cliente in enumerate(clientes, start=1):
            cliente_id, nombre, telefono, direccion = cliente
            fila = ctk.CTkFrame(self.clientes_frame)
            fila.grid(row=row_index, column=0, sticky="ew", padx=10, pady=4)
            fila.grid_columnconfigure((0, 1, 2, 3), weight=1)

            ctk.CTkLabel(fila, text=nombre, anchor="w").grid(row=0, column=0, padx=5, sticky="w")
            ctk.CTkLabel(fila, text=telefono, anchor="w").grid(row=0, column=1, padx=5, sticky="w")
            ctk.CTkLabel(fila, text=direccion, anchor="w").grid(row=0, column=2, padx=5, sticky="w")
            ctk.CTkButton(
                fila,
                text="Editar",
                width=80,
                command=lambda cid=cliente_id, n=nombre, t=telefono, d=direccion: self.editar_cliente(cid, n, t, d)
            ).grid(row=0, column=3, padx=5)
            ctk.CTkButton(
                fila,
                text="Eliminar",
                width=80,
                fg_color="#D44A4A",
                hover_color="#B22222",
                command=lambda cid=cliente_id: self.eliminar_cliente(cid)
            ).grid(row=0, column=4, padx=5)
