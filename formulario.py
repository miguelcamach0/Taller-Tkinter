import tkinter as Ventana
from tkinter import messagebox # Para mostrar alertas de validación

class Formulario:
    def __init__(self):
        self.colorRojo = "red"
        self.colorAmarillo = "yellow"
        self.colorAzul = "blue"
        
        # Arreglo para almacenar los registros de clientes (Requisito 3)
        self.almacenamiento_clientes = []
        
        # Variables para los campos (Requisito 1)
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
        # Campos de texto y etiquetas
        self.entry_nombre = self.crear_campo("Nombre:")
        self.entry_apellido = self.crear_campo("Apellido:")
        self.entry_cedula = self.crear_campo("Cédula/ID:")
        self.entry_telefono = self.crear_campo("Teléfono:")
        self.entry_correo = self.crear_campo("Correo Electrónico:")

        # Etiqueta para mostrar estados (Requisito 2)
        self.label_estado = Ventana.Label(self.formulario, text="Esperando datos...", bg=self.colorRojo, fg="white")
        self.label_estado.pack(pady=5)

        # Botón principal (Requisito 4: llama a una función general)
        boton_enviar = Ventana.Button(
            self.formulario, 
            text="Registrar Cliente", 
            command=self.funcion_general_registro, # Llamada general
            font=("Arial", 12, "bold"),
            bg=self.colorAzul, 
            fg=self.colorAmarillo
        )
        boton_enviar.pack(padx=10, pady=20)

    def crear_campo(self, texto_label):
        """Método auxiliar para no repetir código creando labels y entries."""
        label = Ventana.Label(self.formulario, text=texto_label, bg=self.colorRojo, fg="white", anchor="w", width=30)
        label.pack(padx=10, pady=2)
        entrada = Ventana.Entry(self.formulario, bg=self.colorAmarillo)
        entrada.pack(padx=10, pady=5, fill="x")
        return entrada

    # --- REQUISITO 4: Función General ---
    def funcion_general_registro(self):
        """Orquestador: valida, captura, guarda y limpia."""
        if self.validar_campos():
            datos = self.capturar_datos()
            self.guardar_en_arreglo(datos)
            self.limpiar_formulario()
            messagebox.showinfo("Éxito", "Cliente registrado correctamente.")
        else:
            messagebox.showwarning("Atención", "Todos los campos son obligatorios.")

    # --- REQUISITOS 2 y 3: Métodos específicos ---
    def validar_campos(self):
        """Verifica si los campos están vacíos (Requisito 2)."""
        campos = [
            self.entry_nombre.get(), self.entry_apellido.get(),
            self.entry_cedula.get(), self.entry_telefono.get(),
            self.entry_correo.get()
        ]
        
        if all(campos): # Si todos tienen contenido
            self.label_estado.config(text="Estado: Válido ✅", fg="lime")
            return True
        else:
            self.label_estado.config(text="Estado: Campos incompletos ❌", fg="orange")
            return False

    def capturar_datos(self):
        """Obtiene la información de los entries."""
        return {
            "nombre": self.entry_nombre.get(),
            "apellido": self.entry_apellido.get(),
            "cedula": self.entry_cedula.get(),
            "telefono": self.entry_telefono.get(),
            "correo": self.entry_correo.get()
        }

    def guardar_en_arreglo(self, datos):
        """Almacena la información en el arreglo (Requisito 3)."""
        self.almacenamiento_clientes.append(datos)
        print(f"Base de datos actualizada: {self.almacenamiento_clientes}")

    def limpiar_formulario(self):
        """Limpia los campos para un nuevo registro."""
        self.entry_nombre.delete(0, Ventana.END)
        self.entry_apellido.delete(0, Ventana.END)
        self.entry_cedula.delete(0, Ventana.END)
        self.entry_telefono.delete(0, Ventana.END)
        self.entry_correo.delete(0, Ventana.END)