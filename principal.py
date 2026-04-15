from formulario import Formulario

# **** Zona de código principal ****
obj_formulario = Formulario()          # Creo una instancia de la clase
aux_formulario = obj_formulario.iniciar_ventana()  # Ejecuto el método que construye la ventana

# Línea 8: traer la ventana al bucle de eventos de Tkinter
aux_formulario.mainloop()              # Siempre debe ir al final
