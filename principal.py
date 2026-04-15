from formulario import Formulario


# ------------------------------
# ZONA PRINCIPAL
# ------------------------------

# Crear instancia de la clase
obj_formulario = Formulario()

# Inicializar ventana principal
aux_formulario = obj_formulario.iniciar_ventana()

# Crear componentes del formulario
obj_formulario.iniciar_preguntas()

# Ejecutar aplicación
aux_formulario.mainloop()
