# ============================
# IMPORTACIONES
# ============================
import tkinter as tk
from tkinter import messagebox

from src.interfaz_registro import RegistroApp


# ============================
# CLASE E INTERFAZ DE LOGIN
# ============================
class LoginApp:
    """
    Interfaz de inicio de sesión para el sistema Compensándote.
    """

    # ===================================
    # CONSTANTES DEFINIDA COMO CONTRASEÑA
    # ===================================
    CONTRASENA_CORRECTA = "Caja"

    # ================================================
    # CONSTANTES DE COLORES
    # ================================================
    COLOR_FONDO = "#f0f2f5"
    COLOR_PRIMARIO = "#1a73e8"
    COLOR_BLANCO = "#ffffff"
    COLOR_ROJO = "#ea4335"

    # ===================================
    # CONSTRUCTOR
    # ===================================
    def __init__(self):
        self.ventana = tk.Tk()
        self.ventana.title("Login - Compensándote")
        self.ventana.geometry("450x400")
        self.ventana.configure(bg=self.COLOR_FONDO)
        self.ventana.resizable(False, False)

        self.crear_widgets()
        self.crear_menu()
        self.centrar_ventana()

    # ===================================
    # CENTRAR VENTANA
    # ===================================
    def centrar_ventana(self):
        self.ventana.update_idletasks()
        ancho = 450
        alto = 400
        # Obtener dimensiones de pantalla
        sw = self.ventana.winfo_screenwidth()
        sh = self.ventana.winfo_screenheight()
        
        # Calcular posición
        x = (sw // 2) - (ancho // 2)
        y = (sh // 2) - (alto // 2)
        
        self.ventana.geometry(f"{ancho}x{alto}+{x}+{y}")

    # ===================================
    # WIDGETS
    # ===================================
    def crear_widgets(self):

        main_frame = tk.Frame(
            self.ventana,
            bg=self.COLOR_BLANCO,
            bd=0,
            highlightthickness=1,
            highlightbackground="#dadce0",
        )
        main_frame.place(relx=0.5, rely=0.5, anchor="center", width=350, height=300)

        tk.Label(
            main_frame,
            text="Login Compensándote",
            font=("Segoe UI", 16, "bold"),
            bg=self.COLOR_BLANCO,
            fg=self.COLOR_PRIMARIO,
        ).pack(pady=(30, 10))

        tk.Label(
            main_frame,
            text="Gestión de Afiliados",
            font=("Segoe UI", 10),
            bg=self.COLOR_BLANCO,
            fg="#5f6368",
        ).pack()

        input_frame = tk.Frame(main_frame, bg=self.COLOR_BLANCO)
        input_frame.pack(pady=20, padx=40, fill="x")

        tk.Label(
            input_frame,
            text="Clave de acceso:",
            font=("Segoe UI", 9),
            bg=self.COLOR_BLANCO,
        ).pack(anchor="w", pady=(0, 5))

        self.entry_contrasena = tk.Entry(
            input_frame,
            show="*",
            font=("Segoe UI", 12),
            bg="#f1f3f4",
            bd=0,
            highlightthickness=1,
            highlightbackground="#dadce0",
        )
        self.entry_contrasena.pack(fill="x", ipady=8)
        self.entry_contrasena.focus_set()

        self.entry_contrasena.bind("<Return>", lambda e: self.validar_acceso())

        # ============================
        # CONTENEDOR BOTONES
        # ============================
        btn_frame = tk.Frame(main_frame, bg=self.COLOR_BLANCO)
        btn_frame.pack(pady=(10, 10), fill="x", padx=20)

        # BOTÓN INGRESAR (AZUL)
        self.btn_ingresar = tk.Button(
            btn_frame,
            text="INGRESAR",
            command=self.validar_acceso,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_PRIMARIO,
            fg="white",
            activebackground="#174ea6",
            activeforeground="white",
            cursor="hand2",
            bd=0,
            width=15,
            height=2,
        )
        self.btn_ingresar.pack(side="left", expand=True, fill="x", padx=(0, 5))

        # BOTÓN SALIR (ROJO)
        self.btn_salir = tk.Button(
            btn_frame,
            text="SALIR",
            command=self.ventana.destroy,
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_ROJO,
            fg="white",
            activebackground="#b71c1c",
            activeforeground="white",
            cursor="hand2",
            bd=0,
            width=15,
            height=2,
        )
        self.btn_salir.pack(side="left", expand=True, fill="x", padx=(5, 0))

        tk.Label(
            self.ventana,
            text="Autor: Cristian Andres Castro Rojas",
            font=("Segoe UI", 8),
            bg=self.COLOR_FONDO,
            fg="#5f6368",
        ).pack(side="bottom", pady=10)

    # ===================================
    # MENÚ ACERCA DE (UN SOLO CLIC)
    # ===================================
    def crear_menu(self):
        menu_bar = tk.Menu(self.ventana)
        self.ventana.config(menu=menu_bar)

        menu_bar.add_command(label="Acerca de", command=self.acerca_de)

    def acerca_de(self):
        messagebox.showinfo(
            "Acerca de",
            "Curso: Estructura de Datos\n"
            "Nombre del estudiante: Cristian Andrés Castro Rojas\n"
            "Grupo colaborativo: 301305_80",
        )

    # ===================================
    # VALIDAR ACCESO
    # ===================================
    def validar_acceso(self):
        if self.entry_contrasena.get() == self.CONTRASENA_CORRECTA:
            self.ventana.withdraw()
            RegistroApp()
        else:
            messagebox.showerror("Error", "Contraseña incorrecta")
            self.entry_contrasena.delete(0, tk.END)

    # ===================================
    # EJECUTAR
    # ===================================
    def ejecutar(self):
        self.ventana.mainloop()
