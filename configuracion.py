import customtkinter as ctk


class ConfiguracionFrame(ctk.CTkFrame):

    def __init__(self, master):
        super().__init__(master, fg_color="#222222")
        self.build_ui()

    def build_ui(self):
        titulo = ctk.CTkLabel(
            self,
            text="CONFIGURACIÓN",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=(15, 10))

        panel = ctk.CTkFrame(self, fg_color="#1f1f1f")
        panel.pack(fill="both", expand=True, padx=20, pady=10)
        panel.grid_columnconfigure(1, weight=1)

        ctk.CTkLabel(panel, text="Tema de la aplicación", anchor="w").grid(row=0, column=0, sticky="w", padx=10, pady=(20, 5))
        self.tema = ctk.CTkOptionMenu(panel, values=["dark", "light", "system"], width=180, command=self.cambiar_tema)
        self.tema.grid(row=0, column=1, padx=10, pady=(20, 5))
        self.tema.set("dark")

        ctk.CTkLabel(panel, text="Tema de color", anchor="w").grid(row=1, column=0, sticky="w", padx=10, pady=5)
        self.color = ctk.CTkOptionMenu(panel, values=["blue", "green", "dark-blue"], width=180, command=self.cambiar_color)
        self.color.grid(row=1, column=1, padx=10, pady=5)
        self.color.set("blue")

        ctk.CTkLabel(panel, text="Ruta de la base de datos", anchor="w").grid(row=2, column=0, sticky="w", padx=10, pady=5)
        ctk.CTkLabel(panel, text="database/barberia.db", anchor="w", text_color="gray80").grid(row=2, column=1, sticky="w", padx=10, pady=5)

        ctk.CTkLabel(panel, text="").grid(row=3, column=0, columnspan=2, pady=10)
        ctk.CTkLabel(panel, text="Ajusta el tema para cambiar la apariencia de la aplicación.", wraplength=500).grid(row=4, column=0, columnspan=2, padx=10, pady=5)

    def cambiar_tema(self, valor):
        ctk.set_appearance_mode(valor)

    def cambiar_color(self, valor):
        ctk.set_default_color_theme(valor)
