import tkinter as Ventana # "Ventana" es el sobrenombre asignado a tkinter

class Formulario:
    #Se inicia el constructor
    def __init__(self):
        self.colorRojo ="red"
        self.colorAmarillo = "yellow"
        self.entry_nombre = ""
        self.label_resultado = ""
        self.formulario = ""

    def iniciar_ventana(self):
        self.formulario = Ventana.Tk() # crea la ventana
        self.formulario.title("Registro de Cliente.") # crea título de la ventana
        self.formulario.geometry("700x300") # Establece el tamaño de la 
        self.formulario.resizable(False, False) # Bloquea el cambio de tamaño de la ventana
        self.formulario.configure(bg = "red", cursor = "hand2")
        return self.formulario
    
    def iniciar_preguntas(self):
        # label → títulos externos o textos
        labelNombre = Ventana.Label(self.formulario,text="Digite el nombre del cliente:")
        labelNombre. configure(padx=10 , pady = 10, anchor="w", borderwidth=2, fg="blue", cursor="hand1")
        labelNombre.pack()

        # entry → input text → cajitas de texto
        self.entry_nombre = Ventana.Entry(self.formulario)
        self.entry_nombre.configure(bg = "yellow")
        self.entry_nombre.pack(padx=10, pady=10)

        #button → botón
        boton_enviar = Ventana.Button(self.formulario, text="Enviar", font = ("Arial", 16, "bold"), command=self.hacer_click)
        boton_enviar.configure(bg="blue", fg= self.colorAmarillo, width=30)
        boton_enviar.pack(padx=10, pady=10)

    def hacer_click(self):
        print("click...")

    def tomar_datos(self):
        aux_dato = self.entry_nombre.get()
        self.imprimir_datos(aux_dato)

    def imprimir_datos(self, aux_dato):
        labelResultado = Ventana.Label(self.formulario, text = aux_dato)
        labelResultado.configure(bg = self.colorAmarillo)
        labelResultado.pack(padx=10, pady=10)