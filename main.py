import customtkinter as ctk
from interfaz import DavidBarberApp
from base_datos import crear_tablas

# Inicializar base de datos
crear_tablas()

# Configuración de la aplicación
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Ventana principal
ventana = ctk.CTk()
app = DavidBarberApp(ventana)

# Ejecutar aplicación
ventana.mainloop()

