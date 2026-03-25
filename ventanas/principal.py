from formulario import Formulario

# **** Zona de código principal ****
obj_formulario = Formulario() # creo una instancia
aux_formulario = obj_formulario.iniciar_ventana() # ejecuto método del formulario
obj_formulario.iniciar_preguntas() # retorno

# línea 8 es traer la ventana...
aux_formulario.mainloop() # siempre ir al final

