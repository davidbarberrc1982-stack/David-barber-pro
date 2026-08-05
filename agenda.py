import customtkinter as ctk
from datetime import date
from base_datos import conectar


class AgendaFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#222222")

        titulo = ctk.CTkLabel(
            self,
            text="AGENDA DE CITAS",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(15, 5))

        contenido = ctk.CTkFrame(self, fg_color="#1f1f1f")
        contenido.pack(fill="both", expand=True, padx=20, pady=10)

        formulario = ctk.CTkFrame(contenido, fg_color="#222222")
        formulario.pack(side="left", fill="both", expand=True, padx=(0, 10), pady=5)
        formulario.grid_columnconfigure(1, weight=1)

        lista_panel = ctk.CTkFrame(contenido, fg_color="#222222")
        lista_panel.pack(side="left", fill="both", expand=True, pady=5)

        # Cliente existente
        ctk.CTkLabel(formulario, text="Cliente", anchor="w").grid(row=0, column=0, sticky="w", padx=10, pady=(15, 5))
        self.cliente_menu = ctk.CTkOptionMenu(formulario, values=["Manual"], width=260, command=self.on_cliente_select)
        self.cliente_menu.grid(row=0, column=1, sticky="ew", padx=10, pady=(15, 5))
        self.cliente_menu.set("Manual")
        self.clientes_data = {}

        # Nombre
        ctk.CTkLabel(formulario, text="Nombre", anchor="w").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.nombre = ctk.CTkEntry(formulario, width=260)
        self.nombre.grid(row=1, column=1, sticky="ew", padx=10, pady=5)

        # Teléfono
        ctk.CTkLabel(formulario, text="Teléfono", anchor="w").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        self.telefono = ctk.CTkEntry(formulario, width=260)
        self.telefono.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        # Fecha
        ctk.CTkLabel(formulario, text="Fecha", anchor="w").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        fecha_frame = ctk.CTkFrame(formulario)
        fecha_frame.grid(row=2, column=1, sticky="ew", padx=10, pady=5)

        dias = [f"{i:02d}" for i in range(1, 32)]
        meses = [f"{i:02d}" for i in range(1, 13)]
        anios = [str(year) for year in range(date.today().year, date.today().year + 3)]

        self.fecha_dia = ctk.CTkOptionMenu(fecha_frame, values=dias, width=70)
        self.fecha_mes = ctk.CTkOptionMenu(fecha_frame, values=meses, width=70)
        self.fecha_ano = ctk.CTkOptionMenu(fecha_frame, values=anios, width=90)
        self.fecha_dia.grid(row=0, column=0, padx=3)
        self.fecha_mes.grid(row=0, column=1, padx=3)
        self.fecha_ano.grid(row=0, column=2, padx=3)
        self.set_fecha(date.today().strftime("%Y-%m-%d"))

        # Hora
        ctk.CTkLabel(formulario, text="Hora", anchor="w").grid(row=3, column=0, sticky="w", padx=10, pady=5)
        hora_frame = ctk.CTkFrame(formulario)
        hora_frame.grid(row=3, column=1, sticky="ew", padx=10, pady=5)

        horas = [f"{i:02d}" for i in range(1, 13)]
        minutos = ["00", "15", "30", "45"]
        self.hora_hora = ctk.CTkOptionMenu(hora_frame, values=horas, width=70)
        self.hora_minuto = ctk.CTkOptionMenu(hora_frame, values=minutos, width=70)
        self.hora_ampm = ctk.CTkOptionMenu(hora_frame, values=["AM", "PM"], width=70)
        self.hora_hora.grid(row=0, column=0, padx=3)
        self.hora_minuto.grid(row=0, column=1, padx=3)
        self.hora_ampm.grid(row=0, column=2, padx=3)
        self.set_hora("03:30 PM")

        # Servicio
        ctk.CTkLabel(formulario, text="Servicio", anchor="w").grid(row=4, column=0, sticky="w", padx=10, pady=5)
        self.servicio = ctk.CTkEntry(formulario, width=260)
        self.servicio.grid(row=4, column=1, sticky="ew", padx=10, pady=5)

        # Precio
        ctk.CTkLabel(formulario, text="Precio", anchor="w").grid(row=5, column=0, sticky="w", padx=10, pady=5)
        self.precio = ctk.CTkEntry(formulario, width=260)
        self.precio.grid(row=5, column=1, sticky="ew", padx=10, pady=5)

        # Botón Guardar
        boton = ctk.CTkButton(
            formulario,
            text="GUARDAR",
            width=180,
            height=40,
            command=self.guardar
        )
        boton.grid(row=6, column=0, columnspan=2, pady=(15, 5))

        # Mensaje
        self.mensaje = ctk.CTkLabel(
            formulario,
            text="",
            text_color="green"
        )
        self.mensaje.grid(row=7, column=0, columnspan=2, pady=(5, 10))

        self.editar_id = None
        self.cliente_id = None

        filtro_frame = ctk.CTkFrame(lista_panel, fg_color="#333333")
        filtro_frame.pack(fill="x", padx=10, pady=10)
        ctk.CTkLabel(filtro_frame, text="Filtrar fecha:").grid(row=0, column=0, padx=5, pady=5)

        self.filtro_dia = ctk.CTkOptionMenu(filtro_frame, values=[f"{i:02d}" for i in range(1, 32)], width=70)
        self.filtro_mes = ctk.CTkOptionMenu(filtro_frame, values=[f"{i:02d}" for i in range(1, 13)], width=70)
        self.filtro_ano = ctk.CTkOptionMenu(filtro_frame, values=[str(year) for year in range(date.today().year, date.today().year + 3)], width=90)
        self.filtro_dia.grid(row=0, column=1, padx=3)
        self.filtro_mes.grid(row=0, column=2, padx=3)
        self.filtro_ano.grid(row=0, column=3, padx=3)
        self.filtro_dia.set(date.today().strftime("%d"))
        self.filtro_mes.set(date.today().strftime("%m"))
        self.filtro_ano.set(date.today().strftime("%Y"))

        ctk.CTkButton(filtro_frame, text="FILTRAR", width=100, command=self.filtrar_citas).grid(row=0, column=4, padx=8)
        ctk.CTkButton(filtro_frame, text="TODAS", width=100, command=self.mostrar_todas_citas).grid(row=0, column=5, padx=8)

        ctk.CTkLabel(lista_panel, text="Citas Registradas", font=("Arial", 16, "bold")).pack(pady=(0, 10))
        self.citas_frame = ctk.CTkScrollableFrame(lista_panel, width=560, height=360)
        self.citas_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.citas_frame.grid_columnconfigure(0, weight=1)

        self.filtro_fecha = None
        self.cargar_clientes_opciones()
        self.cargar_citas()

    def guardar(self):

        try:
            nombre, telefono, fecha, hora, servicio, precio = self.validar_campos()
            cliente_id = self.cliente_id

            conexion = conectar()
            cursor = conexion.cursor()

            if self.editar_id is None:
                cursor.execute("""
                    INSERT INTO citas
                    (cliente, cliente_id, telefono, fecha, hora, servicio, precio)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (
                    nombre,
                    cliente_id,
                    telefono,
                    fecha,
                    hora,
                    servicio,
                    precio
                ))
                mensaje = "✅ Cita guardada correctamente"
            else:
                cursor.execute("""
                    UPDATE citas
                    SET cliente = ?, cliente_id = ?, telefono = ?, fecha = ?, hora = ?, servicio = ?, precio = ?
                    WHERE id = ?
                """, (
                    nombre,
                    cliente_id,
                    telefono,
                    fecha,
                    hora,
                    servicio,
                    precio,
                    self.editar_id
                ))
                mensaje = "✅ Cita actualizada correctamente"

            conexion.commit()
            conexion.close()

            self.limpiar_campos()
            self.mensaje.configure(text=mensaje, text_color="green")
            self.cargar_citas()

        except Exception as e:
            print("ERROR:", e)
            self.mensaje.configure(text=f"❌ {e}", text_color="red")

    def on_cliente_select(self, value):
        if value == "Manual":
            self.cliente_id = None
            return

        cliente = self.clientes_data.get(value)
        if cliente:
            cliente_id, nombre, telefono = cliente
            self.cliente_id = cliente_id
            self.nombre.delete(0, "end")
            self.telefono.delete(0, "end")
            self.nombre.insert(0, nombre)
            self.telefono.insert(0, telefono)

    def cargar_clientes_opciones(self):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT id, nombre, telefono FROM clientes ORDER BY nombre")
        clientes = cursor.fetchall()
        conexion.close()

        opciones = ["Manual"]
        self.clientes_data = {}
        for cliente_id, nombre, telefono in clientes:
            texto = f"{cliente_id} - {nombre}"
            opciones.append(texto)
            self.clientes_data[texto] = (cliente_id, nombre, telefono)

        self.cliente_menu.configure(values=opciones)
        self.cliente_menu.set("Manual")

    def filtrar_citas(self):
        self.filtro_fecha = f"{self.filtro_ano.get()}-{self.filtro_mes.get()}-{self.filtro_dia.get()}"
        self.cargar_citas()

    def mostrar_todas_citas(self):
        self.filtro_fecha = None
        self.cargar_citas()

    def validar_campos(self):
        nombre = self.nombre.get().strip()
        telefono = self.telefono.get().strip()
        fecha = self.get_fecha().strip()
        hora = self.get_hora().strip()
        servicio = self.servicio.get().strip()
        precio_texto = self.precio.get().strip()

        if not nombre:
            raise ValueError("El nombre del cliente es obligatorio")
        if not telefono:
            raise ValueError("El teléfono es obligatorio")
        if not fecha:
            raise ValueError("La fecha es obligatoria")
        if not hora:
            raise ValueError("La hora es obligatoria")
        if not servicio:
            raise ValueError("El servicio es obligatorio")
        if not precio_texto:
            raise ValueError("El precio es obligatorio")

        try:
            precio = float(precio_texto)
        except ValueError:
            raise ValueError("El precio debe ser un número válido")

        return nombre, telefono, fecha, hora, servicio, precio

    def get_fecha(self):
        return f"{self.fecha_ano.get()}-{self.fecha_mes.get()}-{self.fecha_dia.get()}"

    def set_fecha(self, fecha_texto):
        ano, mes, dia = fecha_texto.split("-")
        self.fecha_ano.set(ano)
        self.fecha_mes.set(mes)
        self.fecha_dia.set(dia)

    def get_hora(self):
        return f"{self.hora_hora.get()}:{self.hora_minuto.get()} {self.hora_ampm.get()}"

    def set_hora(self, hora_texto):
        hora_partes = hora_texto.split(" ")
        if len(hora_partes) != 2:
            return
        hora_min, ampm = hora_partes
        hora, minuto = hora_min.split(":")
        self.hora_hora.set(hora)
        self.hora_minuto.set(minuto)
        self.hora_ampm.set(ampm)

    def limpiar_campos(self):
        self.nombre.delete(0, "end")
        self.telefono.delete(0, "end")
        self.set_fecha(date.today().strftime("%Y-%m-%d"))
        self.set_hora("03:30 PM")
        self.servicio.delete(0, "end")
        self.precio.delete(0, "end")
        self.editar_id = None

    def editar_cita(self, cita_id, cliente, telefono, fecha, hora, servicio, precio):
        self.editar_id = cita_id
        self.nombre.delete(0, "end")
        self.telefono.delete(0, "end")
        self.servicio.delete(0, "end")
        self.precio.delete(0, "end")

        self.nombre.insert(0, cliente)
        self.telefono.insert(0, telefono)
        self.set_fecha(fecha)
        self.set_hora(hora)
        self.servicio.insert(0, servicio)
        self.precio.insert(0, str(precio))

        self.mensaje.configure(text="✏️ Editando cita", text_color="yellow")

    def eliminar_cita(self, cita_id):
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM citas WHERE id = ?", (cita_id,))
        conexion.commit()
        conexion.close()
        self.mensaje.configure(text="🗑️ Cita eliminada", text_color="green")
        self.cargar_citas()

    def cargar_citas(self):
        for widget in self.citas_frame.winfo_children():
            widget.destroy()

        conexion = conectar()
        cursor = conexion.cursor()
        if self.filtro_fecha:
            cursor.execute("SELECT id, cliente_id, cliente, telefono, fecha, hora, servicio, precio FROM citas WHERE fecha = ? ORDER BY fecha, hora", (self.filtro_fecha,))
        else:
            cursor.execute("SELECT id, cliente_id, cliente, telefono, fecha, hora, servicio, precio FROM citas ORDER BY fecha, hora")
        citas = cursor.fetchall()
        conexion.close()

        if not citas:
            ctk.CTkLabel(
                self.citas_frame,
                text="No hay citas registradas.",
                text_color="gray80"
            ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
            return

        encabezado = ctk.CTkFrame(self.citas_frame)
        encabezado.grid(row=0, column=0, sticky="ew", padx=10, pady=(0, 5))
        encabezado.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=1)

        for idx, texto in enumerate(["Cliente", "Teléfono", "Fecha", "Hora", "Servicio", "Precio", "", ""]):
            ctk.CTkLabel(
                encabezado,
                text=texto,
                font=("Arial", 12, "bold")
            ).grid(row=0, column=idx, padx=5, sticky="w")

        for row_index, cita in enumerate(citas, start=1):
            cita_id, cliente_id, cliente, telefono, fecha, hora, servicio, precio = cita
            fila = ctk.CTkFrame(self.citas_frame, fg_color="#262626" if row_index % 2 == 0 else "#222222")
            fila.grid(row=row_index, column=0, sticky="ew", padx=10, pady=2)
            fila.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=1)

            valores = [cliente, telefono, fecha, hora, servicio, f"${precio:.2f}"]
            for col_index, texto in enumerate(valores):
                ctk.CTkLabel(
                    fila,
                    text=texto,
                    anchor="w"
                ).grid(row=0, column=col_index, padx=5, sticky="w")

            ctk.CTkButton(
                fila,
                text="Editar",
                width=80,
                command=lambda cid=cita_id, c=cliente, t=telefono, f=fecha, h=hora, s=servicio, p=precio: self.editar_cita(cid, c, t, f, h, s, p)
            ).grid(row=0, column=6, padx=5)

            ctk.CTkButton(
                fila,
                text="Eliminar",
                width=80,
                fg_color="#D44A4A",
                hover_color="#B22222",
                command=lambda cid=cita_id: self.eliminar_cita(cid)
            ).grid(row=0, column=7, padx=5)
