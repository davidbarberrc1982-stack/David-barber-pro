import customtkinter as ctk
from datetime import date
from base_datos import conectar


class CajaFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#222222")

        self.venta_id = None
        self.build_ui()
        self.cargar_ventas()

    def build_ui(self):
        titulo = ctk.CTkLabel(
            self,
            text="CAJA Y MOVIMIENTOS",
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

        ctk.CTkLabel(formulario, text="Concepto", anchor="w").grid(row=0, column=0, sticky="w", padx=10, pady=(15, 5))
        self.descripcion = ctk.CTkEntry(formulario, width=260)
        self.descripcion.grid(row=0, column=1, sticky="ew", padx=10, pady=(15, 5))

        ctk.CTkLabel(formulario, text="Monto", anchor="w").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.monto = ctk.CTkEntry(formulario, width=260)
        self.monto.grid(row=1, column=1, sticky="ew", padx=10, pady=5)

        ctk.CTkLabel(formulario, text="Fecha", anchor="w").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.fecha = ctk.CTkEntry(formulario, width=260, placeholder_text=date.today().strftime("%Y-%m-%d"))
        self.fecha.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        boton = ctk.CTkButton(
            formulario,
            text="REGISTRAR MOVIMIENTO",
            width=220,
            height=40,
            command=self.guardar_venta
        )
        boton.grid(row=3, column=0, columnspan=2, pady=(15, 5))

        self.total_label = ctk.CTkLabel(formulario, text="Total: $0.00", font=("Arial", 16, "bold"))
        self.total_label.grid(row=4, column=0, columnspan=2, pady=(10, 5))

        self.mensaje = ctk.CTkLabel(formulario, text="", text_color="green")
        self.mensaje.grid(row=5, column=0, columnspan=2, pady=(5, 10))

        ctk.CTkLabel(lista_panel, text="Movimientos de caja", font=("Arial", 16, "bold")).pack(pady=(15, 10))
        self.ventas_frame = ctk.CTkScrollableFrame(lista_panel, width=520, height=350)
        self.ventas_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.ventas_frame.grid_columnconfigure(0, weight=1)

    def guardar_venta(self):
        descripcion = self.descripcion.get().strip()
        monto_texto = self.monto.get().strip()
        fecha = self.fecha.get().strip() or date.today().strftime("%Y-%m-%d")

        if not descripcion:
            self.mensaje.configure(text="❌ El concepto es obligatorio", text_color="red")
            return
        if not monto_texto:
            self.mensaje.configure(text="❌ El monto es obligatorio", text_color="red")
            return

        try:
            monto = float(monto_texto)
        except ValueError:
            self.mensaje.configure(text="❌ El monto debe ser un número", text_color="red")
            return

        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO ventas (descripcion, monto, fecha) VALUES (?, ?, ?)",
            (descripcion, monto, fecha)
        )
        conexion.commit()
        conexion.close()

        self.descripcion.delete(0, "end")
        self.monto.delete(0, "end")
        self.fecha.delete(0, "end")

        self.mensaje.configure(text="✅ Movimiento registrado", text_color="green")
        self.cargar_ventas()

    def eliminar_venta(self, venta_id):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM ventas WHERE id = ?", (venta_id,))
        conexion.commit()
        conexion.close()
        self.mensaje.configure(text="🗑️ Movimiento eliminado", text_color="green")
        self.cargar_ventas()

    def cargar_ventas(self):
        for widget in self.ventas_frame.winfo_children():
            widget.destroy()

        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, fecha, descripcion, monto FROM ventas ORDER BY fecha DESC")
        ventas = cursor.fetchall()
        conexion.close()

        if not ventas:
            ctk.CTkLabel(
                self.ventas_frame,
                text="No hay movimientos registrados.",
                text_color="gray80"
            ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
            self.total_label.configure(text="Total: $0.00")
            return

        for row_index, venta in enumerate(ventas, start=1):
            venta_id, fecha, descripcion, monto = venta
            fila = ctk.CTkFrame(self.ventas_frame)
            fila.grid(row=row_index, column=0, sticky="ew", padx=10, pady=4)
            fila.grid_columnconfigure((0, 1, 2, 3), weight=1)

            ctk.CTkLabel(fila, text=fecha, anchor="w").grid(row=0, column=0, padx=5, sticky="w")
            ctk.CTkLabel(fila, text=descripcion, anchor="w").grid(row=0, column=1, padx=5, sticky="w")
            ctk.CTkLabel(fila, text=f"${monto:.2f}", anchor="w").grid(row=0, column=2, padx=5, sticky="w")
            ctk.CTkButton(
                fila,
                text="Eliminar",
                width=90,
                fg_color="#D44A4A",
                hover_color="#B22222",
                command=lambda vid=venta_id: self.eliminar_venta(vid)
            ).grid(row=0, column=3, padx=5)

        self.actualizar_total()

    def actualizar_total(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT COALESCE(SUM(monto), 0) FROM ventas")
        row = cursor.fetchone()
        total = row[0] if isinstance(row, (list, tuple)) else (row.get(list(row.keys())[0]) if hasattr(row, 'keys') else 0)
        conexion.close()
        self.total_label.configure(text=f"Total: ${total:.2f}")
