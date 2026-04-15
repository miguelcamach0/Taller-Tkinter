import tkinter as Ventana
from tkinter import messagebox


class Formulario:

    def __init__(self):
        # Colores
        self.colorRojo = "red"
        self.colorAmarillo = "yellow"
        self.colorAzul = "blue"

        # Arreglo para almacenar registros de clientes
        self.almacenamiento_clientes = []

        # Variables de interfaz
        self.formulario = None
        self.entry_nombre = None
        self.entry_apellido = None
        self.entry_cedula = None
        self.entry_telefono = None
        self.entry_correo = None
        self.label_estado = None

    def iniciar_ventana(self):
        self.formulario = Ventana.Tk()
        self.formulario.title("Registro de Cliente")
        self.formulario.geometry("400x600")
        self.formulario.resizable(False, False)
        self.formulario.configure(bg=self.colorRojo)

        return self.formulario

    def iniciar_preguntas(self):
        # Campos de texto
        self.entry_nombre = self.crear_campo("Nombre:")
        self.entry_apellido = self.crear_campo("Apellido:")
        self.entry_cedula = self.crear_campo("Cédula/ID:")
        self.entry_telefono = self.crear_campo("Teléfono:")
        self.entry_correo = self.crear_campo("Correo Electrónico:")

        # Etiqueta de estado
        self.label_estado = Ventana.Label(
            self.formulario,
            text="Esperando datos...",
            bg=self.colorRojo,
            fg="white"
        )
        self.label_estado.pack(pady=5)

        # Botón principal
        boton_enviar = Ventana.Button(
            self.formulario,
            text="Registrar Cliente",
            command=self.funcion_general_registro,
            font=("Arial", 12, "bold"),
            bg=self.colorAzul,
            fg=self.colorAmarillo
        )
        boton_enviar.pack(padx=10, pady=20)

    def crear_campo(self, texto_label):
        """Crea un label y un entry."""

        label = Ventana.Label(
            self.formulario,
            text=texto_label,
            bg=self.colorRojo,
            fg="white",
            anchor="w",
            width=30
        )
        label.pack(padx=10, pady=2)

        entrada = Ventana.Entry(
            self.formulario,
            bg=self.colorAmarillo
        )
        entrada.pack(padx=10, pady=5, fill="x")

        return entrada

    # ------------------------------
    # FUNCIÓN GENERAL
    # ------------------------------
    def funcion_general_registro(self):
        """Valida, captura, guarda y limpia."""

        if self.validar_campos():
            datos = self.capturar_datos()
            self.guardar_en_arreglo(datos)
            self.limpiar_formulario()

            messagebox.showinfo(
                "Éxito",
                "Cliente registrado correctamente."
            )
        else:
            messagebox.showwarning(
                "Atención",
                "Todos los campos son obligatorios."
            )

    # ------------------------------
    # MÉTODOS ESPECÍFICOS
    # ------------------------------
    def validar_campos(self):
        """Verifica si los campos están vacíos."""

        campos = [
            self.entry_nombre.get(),
            self.entry_apellido.get(),
            self.entry_cedula.get(),
            self.entry_telefono.get(),
            self.entry_correo.get()
        ]

        if all(campos):
            self.label_estado.config(
                text="Estado: Válido ✅",
                fg="lime"
            )
            return True
        else:
            self.label_estado.config(
                text="Estado: Campos incompletos ❌",
                fg="orange"
            )
            return False

    def capturar_datos(self):
        """Obtiene la información ingresada."""

        return {
            "nombre": self.entry_nombre.get(),
            "apellido": self.entry_apellido.get(),
            "cedula": self.entry_cedula.get(),
            "telefono": self.entry_telefono.get(),
            "correo": self.entry_correo.get()
        }

    def guardar_en_arreglo(self, datos):
        """Guarda los datos en la lista."""

        self.almacenamiento_clientes.append(datos)
        print("Base de datos actualizada:")
        print(self.almacenamiento_clientes)

    def limpiar_formulario(self):
        """Limpia todos los campos."""

        self.entry_nombre.delete(0, Ventana.END)
        self.entry_apellido.delete(0, Ventana.END)
        self.entry_cedula.delete(0, Ventana.END)
        self.entry_telefono.delete(0, Ventana.END)
        self.entry_correo.delete(0, Ventana.END)

