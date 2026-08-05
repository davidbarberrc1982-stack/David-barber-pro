import customtkinter as ctk
from agenda import AgendaFrame
from clientes import ClientesFrame
from caja import CajaFrame
from estadisticas import EstadisticasFrame
from configuracion import ConfiguracionFrame


class DavidBarberApp:

    def __init__(self, root):

        self.root = root
        self.root.title("DAVID BARBER PRO")
        self.root.geometry("1200x700")

        # Colores
        color_menu = "#111111"
        color_fondo = "#1E1E1E"
        color_dorado = "#D4AF37"

        # Panel izquierdo
        menu = ctk.CTkFrame(
            self.root,
            width=220,
            fg_color=color_menu,
            corner_radius=0
        )
        menu.pack(side="left", fill="y")

        # Título
        titulo = ctk.CTkLabel(
            menu,
            text="💈 DAVID\nBARBER PRO",
            font=("Arial", 24, "bold"),
            text_color=color_dorado
        )
        titulo.pack(pady=30)

        # Área principal
        self.principal = ctk.CTkFrame(
            self.root,
            fg_color=color_fondo
        )
        self.principal.pack(side="left", fill="both", expand=True)

        # Botones del menú
        botones = [
            "📅 Agenda",
            "👤 Clientes",
            "💰 Caja",
            "📊 Estadísticas",
            "⚙ Configuración"
        ]

        for texto in botones:

            comando = None

            if texto == "📅 Agenda":
                comando = self.abrir_agenda
            elif texto == "👤 Clientes":
                comando = self.abrir_clientes
            elif texto == "💰 Caja":
                comando = self.abrir_caja
            elif texto == "📊 Estadísticas":
                comando = self.abrir_estadisticas
            elif texto == "⚙ Configuración":
                comando = self.abrir_configuracion

            boton = ctk.CTkButton(
                menu,
                text=texto,
                command=comando,
                height=45,
                fg_color=color_dorado,
                hover_color="#B8860B",
                text_color="black",
                font=("Arial", 15, "bold")
            )

            boton.pack(padx=15, pady=10, fill="x")

        self.pantalla_inicio()

    # -------------------------

    def limpiar_principal(self):

        for widget in self.principal.winfo_children():
            widget.destroy()

    # -------------------------

    def pantalla_inicio(self):

        self.limpiar_principal()

        bienvenida = ctk.CTkLabel(
            self.principal,
            text="Bienvenido a DAVID BARBER PRO",
            font=("Arial", 30, "bold"),
            text_color="white"
        )

        bienvenida.pack(pady=80)

        subtitulo = ctk.CTkLabel(
            self.principal,
            text="Sistema Profesional para Barberías",
            font=("Arial", 18),
            text_color="gray80"
        )

        subtitulo.pack()

    # -------------------------

    def abrir_agenda(self):
        self.limpiar_principal()
        agenda_frame = AgendaFrame(self.principal)
        agenda_frame.pack(expand=True, fill="both", padx=20, pady=20)

    def abrir_clientes(self):
        self.limpiar_principal()
        clientes_frame = ClientesFrame(self.principal)
        clientes_frame.pack(expand=True, fill="both", padx=20, pady=20)

    def abrir_caja(self):
        self.limpiar_principal()
        caja_frame = CajaFrame(self.principal)
        caja_frame.pack(expand=True, fill="both", padx=20, pady=20)

    def abrir_estadisticas(self):
        self.limpiar_principal()
        estadisticas_frame = EstadisticasFrame(self.principal)
        estadisticas_frame.pack(expand=True, fill="both", padx=20, pady=20)

    def abrir_configuracion(self):
        self.limpiar_principal()
        configuracion_frame = ConfiguracionFrame(self.principal)
        configuracion_frame.pack(expand=True, fill="both", padx=20, pady=20)
