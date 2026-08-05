import customtkinter as ctk
from datetime import date
from base_datos import conectar


class EstadisticasFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#222222")
        self.build_ui()
        self.cargar_estadisticas()

    def build_ui(self):
        titulo = ctk.CTkLabel(
            self,
            text="ESTADÍSTICAS",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(15, 10))

        tarjetas = ctk.CTkFrame(self, fg_color="#1f1f1f")
        tarjetas.pack(fill="both", expand=True, padx=20, pady=10)
        tarjetas.grid_columnconfigure((0, 1), weight=1)

        self.card_citas = ctk.CTkFrame(tarjetas, fg_color="#222222")
        self.card_citas.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        self.card_clientes = ctk.CTkFrame(tarjetas, fg_color="#222222")
        self.card_clientes.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        self.card_ingresos = ctk.CTkFrame(tarjetas, fg_color="#222222")
        self.card_ingresos.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        self.card_hoy = ctk.CTkFrame(tarjetas, fg_color="#222222")
        self.card_hoy.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        self.label_citas = ctk.CTkLabel(self.card_citas, text="", font=("Arial", 24, "bold"))
        self.label_citas.pack(pady=25)
        ctk.CTkLabel(self.card_citas, text="Total de citas").pack(pady=(0, 15))

        self.label_clientes = ctk.CTkLabel(self.card_clientes, text="", font=("Arial", 24, "bold"))
        self.label_clientes.pack(pady=25)
        ctk.CTkLabel(self.card_clientes, text="Total de clientes").pack(pady=(0, 15))

        self.label_ingresos = ctk.CTkLabel(self.card_ingresos, text="", font=("Arial", 24, "bold"))
        self.label_ingresos.pack(pady=25)
        ctk.CTkLabel(self.card_ingresos, text="Ingresos totales").pack(pady=(0, 15))

        self.label_hoy = ctk.CTkLabel(self.card_hoy, text="", font=("Arial", 24, "bold"))
        self.label_hoy.pack(pady=25)
        ctk.CTkLabel(self.card_hoy, text="Citas para hoy").pack(pady=(0, 15))

        refrescar = ctk.CTkButton(self, text="REFRESCAR", width=180, command=self.cargar_estadisticas)
        refrescar.pack(pady=10)

    def cargar_estadisticas(self):
        conexion = conectar()
        cursor = conexion.cursor()

        def first_col(row):
            if row is None:
                return 0
            if isinstance(row, (list, tuple)):
                return row[0]
            if isinstance(row, dict):
                return list(row.values())[0]
            # fallback
            try:
                return row[0]
            except Exception:
                return 0

        cursor.execute("SELECT COUNT(*) FROM clientes")
        total_clientes = first_col(cursor.fetchone())

        cursor.execute("SELECT COUNT(*) FROM citas")
        total_citas = first_col(cursor.fetchone())

        cursor.execute("SELECT COALESCE(SUM(monto), 0) FROM ventas")
        total_ingresos = first_col(cursor.fetchone())

        hoy = date.today().strftime("%Y-%m-%d")
        cursor.execute("SELECT COUNT(*) FROM citas WHERE fecha = ?", (hoy,))
        citas_hoy = first_col(cursor.fetchone())

        conexion.close()

        self.label_clientes.configure(text=str(total_clientes))
        self.label_citas.configure(text=str(total_citas))
        self.label_ingresos.configure(text=f"${total_ingresos:.2f}")
        self.label_hoy.configure(text=str(citas_hoy))
