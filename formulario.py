import tkinter as Ventana
from tkinter import ttk
from tkinter import messagebox
import re
 
 
class Formulario:
    def __init__(self):
        # ── Paleta Corporativa Premium ──────────────────────────────
        self.COLOR_FONDO        = "#0f1923"   # Azul noche profundo
        self.COLOR_PANEL        = "#1a2636"   # Panel oscuro
        self.COLOR_TARJETA      = "#1e2d40"   # Tarjeta ligeramente más clara
        self.COLOR_ACENTO       = "#00c6ff"   # Cian eléctrico
        self.COLOR_ACENTO2      = "#0072ff"   # Azul intenso
        self.COLOR_EXITO        = "#00e676"   # Verde éxito
        self.COLOR_PELIGRO      = "#ff5252"   # Rojo error
        self.COLOR_ADVERTENCIA  = "#ffab40"   # Ámbar advertencia
        self.COLOR_TEXTO        = "#e8edf2"   # Texto principal
        self.COLOR_TEXTO_SEC    = "#7a8fa6"   # Texto secundario
        self.COLOR_BORDE        = "#2c4a6e"   # Borde sutil
        self.COLOR_ENTRADA      = "#111d2c"   # Fondo campos de entrada
        self.COLOR_OBLIGATORIO  = "#ff5252"   # Asterisco campos obligatorios
 
        self.ventana = None
        self.contenedor_principal = None
        self.almacenamiento_clientes = []
 
        # Fuentes
        self.FUENTE_TITULO  = ("Segoe UI", 18, "bold")
        self.FUENTE_SUBTIT  = ("Segoe UI", 11, "bold")
        self.FUENTE_NORMAL  = ("Segoe UI", 10)
        self.FUENTE_PEQUEÑA = ("Segoe UI", 9)
        self.FUENTE_BOTON   = ("Segoe UI", 10, "bold")
        self.FUENTE_LABEL   = ("Segoe UI", 9, "bold")
 
    # ──────────────────────────────────────────────────────────────────
    # VENTANA PRINCIPAL
    # ──────────────────────────────────────────────────────────────────
    def iniciar_ventana(self):
        self.ventana = Ventana.Tk()
        self.ventana.title("SysClient Pro · Gestión de Clientes")
        self.ventana.geometry("520x800")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg=self.COLOR_FONDO)
 
        # Barra superior decorativa
        barra_top = Ventana.Frame(self.ventana, bg=self.COLOR_ACENTO, height=3)
        barra_top.pack(fill="x", side="top")
 
        # Header con logo / nombre sistema
        self._crear_header()
 
        # Contenedor dinámico de pantallas
        self.contenedor_principal = Ventana.Frame(
            self.ventana, bg=self.COLOR_FONDO
        )
        self.contenedor_principal.pack(expand=True, fill="both", padx=20, pady=(0, 20))
 
        self.mostrar_login()
        return self.ventana
 
    def _crear_header(self):
        frame_header = Ventana.Frame(self.ventana, bg=self.COLOR_PANEL, pady=12)
        frame_header.pack(fill="x")
 
        # Icono simulado con canvas
        canvas_logo = Ventana.Canvas(
            frame_header, width=36, height=36,
            bg=self.COLOR_PANEL, highlightthickness=0
        )
        canvas_logo.pack(side="left", padx=(20, 10))
        canvas_logo.create_oval(2, 2, 34, 34, fill=self.COLOR_ACENTO2, outline=self.COLOR_ACENTO, width=2)
        canvas_logo.create_text(18, 18, text="SC", fill="white", font=("Segoe UI", 11, "bold"))
 
        # Nombre y versión
        frame_texto = Ventana.Frame(frame_header, bg=self.COLOR_PANEL)
        frame_texto.pack(side="left")
        Ventana.Label(
            frame_texto, text="SysClient Pro",
            bg=self.COLOR_PANEL, fg=self.COLOR_TEXTO,
            font=("Segoe UI", 13, "bold")
        ).pack(anchor="w")
        Ventana.Label(
            frame_texto, text="Sistema de Gestión de Clientes v2.0",
            bg=self.COLOR_PANEL, fg=self.COLOR_TEXTO_SEC,
            font=self.FUENTE_PEQUEÑA
        ).pack(anchor="w")
 
        # Separador inferior del header
        Ventana.Frame(self.ventana, bg=self.COLOR_BORDE, height=1).pack(fill="x")
 
    # ──────────────────────────────────────────────────────────────────
    # UTILIDADES DE UI
    # ──────────────────────────────────────────────────────────────────
    def limpiar_pantalla(self):
        for widget in self.contenedor_principal.winfo_children():
            widget.destroy()
 
    def _seccion(self, padre, titulo):
        """Crea un LabelFrame estilizado como sección."""
        lf = Ventana.LabelFrame(
            padre,
            text=f"  {titulo}  ",
            bg=self.COLOR_TARJETA,
            fg=self.COLOR_ACENTO,
            font=self.FUENTE_SUBTIT,
            bd=1,
            relief="solid",
            padx=12,
            pady=8,
            highlightbackground=self.COLOR_BORDE
        )
        lf.pack(fill="x", pady=(0, 10), padx=2)
        return lf
 
    def _label_campo(self, padre, texto, obligatorio=False):
        """Label con asterisco rojo si el campo es obligatorio."""
        frame = Ventana.Frame(padre, bg=self.COLOR_TARJETA)
        frame.pack(anchor="w", pady=(6, 0))
        Ventana.Label(
            frame, text=texto,
            bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
            font=self.FUENTE_LABEL
        ).pack(side="left")
        if obligatorio:
            Ventana.Label(
                frame, text=" *",
                bg=self.COLOR_TARJETA, fg=self.COLOR_OBLIGATORIO,
                font=self.FUENTE_LABEL
            ).pack(side="left")
 
    def _entry(self, padre, show=None, ancho=None):
        """Entry estilizado."""
        e = Ventana.Entry(
            padre,
            bg=self.COLOR_ENTRADA,
            fg=self.COLOR_TEXTO,
            insertbackground=self.COLOR_ACENTO,
            relief="flat",
            bd=0,
            font=self.FUENTE_NORMAL,
            highlightthickness=1,
            highlightbackground=self.COLOR_BORDE,
            highlightcolor=self.COLOR_ACENTO,
        )
        if show:
            e.config(show=show)
        if ancho:
            e.config(width=ancho)
        e.pack(fill="x", pady=(3, 0), ipady=7)
        return e
 
    def _boton(self, padre, texto, comando, color_bg=None, color_fg="white", ancho=None):
        """Botón estilizado."""
        bg = color_bg or self.COLOR_ACENTO2
        kwargs = dict(
            text=texto, command=comando,
            bg=bg, fg=color_fg,
            font=self.FUENTE_BOTON,
            relief="flat", bd=0,
            cursor="hand2",
            activebackground=self.COLOR_ACENTO,
            activeforeground="white",
            pady=9
        )
        if ancho:
            kwargs["width"] = ancho
        b = Ventana.Button(padre, **kwargs)
        b.pack(fill="x", pady=(4, 0))
        return b
 
    def _mensaje_estado(self, padre, texto="", color=None):
        """Label de retroalimentación visual dentro de la interfaz."""
        lbl = Ventana.Label(
            padre,
            text=texto,
            bg=self.COLOR_TARJETA if color else self.COLOR_FONDO,
            fg=color or self.COLOR_TEXTO_SEC,
            font=self.FUENTE_PEQUEÑA,
            wraplength=420,
            justify="left"
        )
        lbl.pack(anchor="w", pady=(4, 0))
        return lbl
 
    def _separador(self, padre):
        Ventana.Frame(padre, bg=self.COLOR_BORDE, height=1).pack(fill="x", pady=8)
 
    # ──────────────────────────────────────────────────────────────────
    # INTERFAZ 1: LOGIN
    # ──────────────────────────────────────────────────────────────────
    def mostrar_login(self):
        self.limpiar_pantalla()
 
        # Canvas decorativo (círculos de fondo)
        canvas_deco = Ventana.Canvas(
            self.contenedor_principal, height=80,
            bg=self.COLOR_FONDO, highlightthickness=0
        )
        canvas_deco.pack(fill="x")
        canvas_deco.create_oval(-30, -30, 110, 110, fill=self.COLOR_ACENTO2, outline="")
        canvas_deco.create_oval(380, 10, 560, 190, fill=self.COLOR_PANEL, outline="")
        canvas_deco.create_text(
            260, 42, text="Bienvenido de nuevo",
            fill=self.COLOR_TEXTO, font=self.FUENTE_TITULO, anchor="center"
        )
        canvas_deco.create_text(
            260, 65, text="Ingresa tus credenciales para continuar",
            fill=self.COLOR_TEXTO_SEC, font=self.FUENTE_PEQUEÑA, anchor="center"
        )
 
        # Tarjeta principal
        tarjeta = Ventana.Frame(
            self.contenedor_principal,
            bg=self.COLOR_TARJETA,
            bd=1, relief="solid",
            highlightbackground=self.COLOR_BORDE,
            padx=28, pady=22
        )
        tarjeta.pack(fill="both", expand=True)
 
        # ── Campo: Usuario / Correo (Label + Entry) ──
        self._label_campo(tarjeta, "Usuario o correo electrónico", obligatorio=True)
        entry_user = self._entry(tarjeta)
 
        # ── Campo: Contraseña (Label + Entry con show) ──
        self._label_campo(tarjeta, "Contraseña", obligatorio=True)
        entry_pass = self._entry(tarjeta, show="●")
 
        # ── Widget: Checkbutton — recordar sesión ──
        var_recuerda = Ventana.BooleanVar()
        frame_check = Ventana.Frame(tarjeta, bg=self.COLOR_TARJETA)
        frame_check.pack(anchor="w", pady=(10, 0))
        Ventana.Checkbutton(
            frame_check,
            text=" Recordar mi sesión en este equipo",
            variable=var_recuerda,
            bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
            selectcolor=self.COLOR_ENTRADA,
            activebackground=self.COLOR_TARJETA,
            activeforeground=self.COLOR_ACENTO,
            font=self.FUENTE_NORMAL,
            cursor="hand2"
        ).pack(side="left")
 
        # ── Label de retroalimentación visual ──
        lbl_estado_login = self._mensaje_estado(tarjeta)
 
        self._separador(tarjeta)
 
        # ── Widget: Button — INGRESAR ──
        def accion_login():
            usuario = entry_user.get().strip()
            contrasena = entry_pass.get().strip()
            if not usuario or not contrasena:
                lbl_estado_login.config(
                    text="⚠  Todos los campos obligatorios deben completarse.",
                    fg=self.COLOR_ADVERTENCIA,
                    bg=self.COLOR_TARJETA
                )
                return
            lbl_estado_login.config(
                text="✔  Acceso exitoso. Cargando sistema...",
                fg=self.COLOR_EXITO,
                bg=self.COLOR_TARJETA
            )
            self.ventana.after(1000, self.mostrar_registro)
 
        self._boton(tarjeta, "INGRESAR AL SISTEMA", accion_login, color_bg=self.COLOR_ACENTO2)
 
        self._separador(tarjeta)
 
        # ── Enlace a Registro ──
        Ventana.Button(
            tarjeta,
            text="¿No tienes cuenta? → Regístrate aquí",
            command=self.mostrar_registro,
            borderwidth=0,
            bg=self.COLOR_TARJETA,
            fg=self.COLOR_ACENTO,
            font=("Segoe UI", 9, "underline"),
            activebackground=self.COLOR_TARJETA,
            activeforeground=self.COLOR_TEXTO,
            cursor="hand2"
        ).pack(anchor="center", pady=(4, 0))
 
    # ──────────────────────────────────────────────────────────────────
    # INTERFAZ 2: REGISTRO DE CLIENTE
    # ──────────────────────────────────────────────────────────────────
    def mostrar_registro(self):
        self.limpiar_pantalla()
 
        # Título de pantalla
        frame_titulo = Ventana.Frame(self.contenedor_principal, bg=self.COLOR_FONDO)
        frame_titulo.pack(fill="x", pady=(8, 10))
        Ventana.Label(
            frame_titulo, text="Registro de Nuevo Cliente",
            bg=self.COLOR_FONDO, fg=self.COLOR_TEXTO,
            font=self.FUENTE_TITULO
        ).pack(side="left")
        Ventana.Label(
            frame_titulo, text="  Los campos marcados con * son obligatorios",
            bg=self.COLOR_FONDO, fg=self.COLOR_TEXTO_SEC,
            font=self.FUENTE_PEQUEÑA
        ).pack(side="left", pady=(6, 0))
 
        # ── Scroll ──────────────────────────────────────────
        canvas_scroll = Ventana.Canvas(
            self.contenedor_principal,
            bg=self.COLOR_FONDO, highlightthickness=0
        )
        scrollbar = Ventana.Scrollbar(
            self.contenedor_principal, orient="vertical",
            command=canvas_scroll.yview, bg=self.COLOR_PANEL
        )
        canvas_scroll.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        canvas_scroll.pack(side="left", fill="both", expand=True)
 
        frame_form = Ventana.Frame(canvas_scroll, bg=self.COLOR_FONDO)
        ventana_id = canvas_scroll.create_window((0, 0), window=frame_form, anchor="nw")
 
        def ajustar_scroll(event):
            canvas_scroll.configure(scrollregion=canvas_scroll.bbox("all"))
            canvas_scroll.itemconfig(ventana_id, width=canvas_scroll.winfo_width())
 
        frame_form.bind("<Configure>", ajustar_scroll)
        canvas_scroll.bind("<Configure>",
            lambda e: canvas_scroll.itemconfig(ventana_id, width=e.width))
 
        # Soporte rueda del ratón
        def _scroll_rueda(event):
            canvas_scroll.yview_scroll(int(-1 * (event.delta / 120)), "units")
        canvas_scroll.bind_all("<MouseWheel>", _scroll_rueda)
 
        # ── SECCIÓN 1: Identidad ─────────────────────────────
        sec_id = self._seccion(frame_form, "◆  Identidad")
 
        self._label_campo(sec_id, "Nombre completo", obligatorio=True)
        entry_nombre = self._entry(sec_id)
 
        # Fila: Tipo doc + Número doc
        fila_doc = Ventana.Frame(sec_id, bg=self.COLOR_TARJETA)
        fila_doc.pack(fill="x", pady=(6, 0))
 
        col_tipo = Ventana.Frame(fila_doc, bg=self.COLOR_TARJETA)
        col_tipo.pack(side="left", expand=True, fill="x", padx=(0, 8))
        Ventana.Label(col_tipo, text="Tipo de documento *",
                      bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
                      font=self.FUENTE_LABEL).pack(anchor="w", pady=(6, 0))
 
        # ── Widget: Combobox ──
        style_combo = ttk.Style()
        style_combo.theme_use("clam")
        style_combo.configure("Custom.TCombobox",
            fieldbackground=self.COLOR_ENTRADA,
            background=self.COLOR_ENTRADA,
            foreground=self.COLOR_TEXTO,
            selectbackground=self.COLOR_ACENTO2,
            bordercolor=self.COLOR_BORDE,
            arrowcolor=self.COLOR_ACENTO
        )
        combo_doc = ttk.Combobox(
            col_tipo,
            values=["CC – Cédula de Ciudadanía",
                    "TI – Tarjeta de Identidad",
                    "CE – Cédula de Extranjería",
                    "PA – Pasaporte",
                    "NIT – NIT Empresa"],
            state="readonly",
            style="Custom.TCombobox",
            font=self.FUENTE_NORMAL
        )
        combo_doc.pack(fill="x", pady=(3, 0), ipady=5)
 
        col_num = Ventana.Frame(fila_doc, bg=self.COLOR_TARJETA)
        col_num.pack(side="left", expand=True, fill="x")
        Ventana.Label(col_num, text="Número de documento *",
                      bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
                      font=self.FUENTE_LABEL).pack(anchor="w", pady=(6, 0))
        # ── Widget: Entry numérico — número de documento ──
        entry_numdoc = self._entry(col_num)
 
        # Fecha de nacimiento
        self._label_campo(sec_id, "Fecha de nacimiento (dd/mm/aaaa)", obligatorio=True)
        # ── Widget: Entry guiado — fecha ──
        entry_fecha = Ventana.Entry(
            sec_id,
            bg=self.COLOR_ENTRADA, fg=self.COLOR_TEXTO,
            insertbackground=self.COLOR_ACENTO,
            relief="flat", bd=0,
            font=self.FUENTE_NORMAL,
            highlightthickness=1,
            highlightbackground=self.COLOR_BORDE,
            highlightcolor=self.COLOR_ACENTO,
        )
        entry_fecha.insert(0, "dd/mm/aaaa")
        entry_fecha.config(fg=self.COLOR_TEXTO_SEC)
        entry_fecha.pack(fill="x", pady=(3, 0), ipady=7)
 
        # Placeholder effect
        def _on_focus_in_fecha(e):
            if entry_fecha.get() == "dd/mm/aaaa":
                entry_fecha.delete(0, "end")
                entry_fecha.config(fg=self.COLOR_TEXTO)
        def _on_focus_out_fecha(e):
            if not entry_fecha.get():
                entry_fecha.insert(0, "dd/mm/aaaa")
                entry_fecha.config(fg=self.COLOR_TEXTO_SEC)
        entry_fecha.bind("<FocusIn>", _on_focus_in_fecha)
        entry_fecha.bind("<FocusOut>", _on_focus_out_fecha)
 
        # ── SECCIÓN 2: Perfil ────────────────────────────────
        sec_perfil = self._seccion(frame_form, "◆  Perfil y Preferencias")
 
        # Widget: Radiobutton — género
        self._label_campo(sec_perfil, "Género", obligatorio=True)
        var_genero = Ventana.StringVar(value="")
        frame_radio = Ventana.Frame(sec_perfil, bg=self.COLOR_TARJETA)
        frame_radio.pack(anchor="w", pady=(4, 0))
        for valor, etiqueta in [("M", "Masculino"), ("F", "Femenino"), ("O", "Otro"), ("NR", "Prefiero no decir")]:
            Ventana.Radiobutton(
                frame_radio, text=etiqueta, variable=var_genero, value=valor,
                bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
                selectcolor=self.COLOR_ENTRADA,
                activebackground=self.COLOR_TARJETA,
                activeforeground=self.COLOR_ACENTO,
                font=self.FUENTE_NORMAL, cursor="hand2"
            ).pack(side="left", padx=(0, 14))
 
        # Widget: Scale — nivel de prioridad
        self._label_campo(sec_perfil, "Nivel de prioridad del cliente  (1 = Estándar · 10 = VIP)")
        frame_scale = Ventana.Frame(sec_perfil, bg=self.COLOR_TARJETA)
        frame_scale.pack(fill="x", pady=(4, 0))
        var_prioridad = Ventana.IntVar(value=5)
        lbl_val_prioridad = Ventana.Label(
            frame_scale, text="5", width=3,
            bg=self.COLOR_TARJETA, fg=self.COLOR_ACENTO, font=self.FUENTE_SUBTIT
        )
        lbl_val_prioridad.pack(side="right")
        scale_prio = Ventana.Scale(
            frame_scale, from_=1, to=10, orient="horizontal",
            variable=var_prioridad,
            bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
            troughcolor=self.COLOR_ENTRADA,
            activebackground=self.COLOR_ACENTO,
            highlightthickness=0, showvalue=False, bd=0,
            command=lambda v: lbl_val_prioridad.config(text=str(int(float(v))))
        )
        scale_prio.pack(fill="x", side="left", expand=True)
 
        # Widget: Checkbutton múltiple — intereses / servicios
        self._label_campo(sec_perfil, "Servicios de interés (puede marcar varios)")
        servicios = [
            "Asesoría comercial", "Soporte técnico",
            "Consultoría financiera", "Marketing digital",
            "Desarrollo de software", "Capacitación"
        ]
        frame_checks = Ventana.Frame(sec_perfil, bg=self.COLOR_TARJETA)
        frame_checks.pack(anchor="w", pady=(4, 0))
        vars_servicios = []
        for i, srv in enumerate(servicios):
            var = Ventana.BooleanVar()
            vars_servicios.append((srv, var))
            col = i % 2
            row = i // 2
            Ventana.Checkbutton(
                frame_checks, text=srv, variable=var,
                bg=self.COLOR_TARJETA, fg=self.COLOR_TEXTO,
                selectcolor=self.COLOR_ENTRADA,
                activebackground=self.COLOR_TARJETA,
                activeforeground=self.COLOR_ACENTO,
                font=self.FUENTE_NORMAL, cursor="hand2"
            ).grid(row=row, column=col, sticky="w", padx=(0, 20), pady=2)
 
        # ── SECCIÓN 3: Contacto ──────────────────────────────
        sec_contacto = self._seccion(frame_form, "◆  Información de Contacto")
 
        # Widget: Combobox de ciudad / Listbox
        self._label_campo(sec_contacto, "Ciudad de residencia", obligatorio=True)
        ciudades = [
            "Bogotá", "Medellín", "Cali", "Barranquilla",
            "Cartagena", "Cúcuta", "Bucaramanga", "Pereira",
            "Manizales", "Santa Marta", "Ibagué", "Pasto",
            "Villavicencio", "Montería", "Valledupar"
        ]
 
        # Listbox + Scrollbar para ciudad (widget alternativo a Combobox)
        frame_lista = Ventana.Frame(sec_contacto, bg=self.COLOR_TARJETA)
        frame_lista.pack(fill="x", pady=(4, 0))
        scroll_lista = Ventana.Scrollbar(frame_lista, orient="vertical", bg=self.COLOR_PANEL)
        # ── Widget: Listbox ──
        listbox_ciudad = Ventana.Listbox(
            frame_lista, height=4,
            bg=self.COLOR_ENTRADA, fg=self.COLOR_TEXTO,
            selectbackground=self.COLOR_ACENTO2,
            selectforeground="white",
            font=self.FUENTE_NORMAL,
            relief="flat", bd=0,
            highlightthickness=1,
            highlightbackground=self.COLOR_BORDE,
            highlightcolor=self.COLOR_ACENTO,
            yscrollcommand=scroll_lista.set,
            activestyle="none", cursor="hand2"
        )
        scroll_lista.config(command=listbox_ciudad.yview)
        scroll_lista.pack(side="right", fill="y")
        listbox_ciudad.pack(side="left", fill="x", expand=True)
        for c in ciudades:
            listbox_ciudad.insert("end", f"  {c}")
 
        # Dirección
        self._label_campo(sec_contacto, "Dirección de residencia", obligatorio=True)
        # ── Widget: Entry — dirección ──
        entry_direccion = self._entry(sec_contacto)
 
        # ── SECCIÓN 4: Observaciones ─────────────────────────
        sec_obs = self._seccion(frame_form, "◆  Observaciones")
 
        self._label_campo(sec_obs, "Observaciones adicionales")
        # ── Widget: Text — texto largo ──
        txt_obs = Ventana.Text(
            sec_obs, height=5,
            bg=self.COLOR_ENTRADA, fg=self.COLOR_TEXTO,
            insertbackground=self.COLOR_ACENTO,
            relief="flat", bd=0,
            font=self.FUENTE_NORMAL,
            highlightthickness=1,
            highlightbackground=self.COLOR_BORDE,
            highlightcolor=self.COLOR_ACENTO,
            wrap="word",
            pady=6, padx=6
        )
        txt_obs.pack(fill="x", pady=(4, 0))
 
        # ── Label / Message de retroalimentación visual ───────
        lbl_estado_reg = Ventana.Label(
            frame_form, text="",
            bg=self.COLOR_FONDO,
            fg=self.COLOR_TEXTO_SEC,
            font=self.FUENTE_PEQUEÑA,
            wraplength=440, justify="left"
        )
        lbl_estado_reg.pack(anchor="w", pady=(8, 0), padx=2)
 
        # ── Botones de acción ─────────────────────────────────
        frame_botones = Ventana.Frame(frame_form, bg=self.COLOR_FONDO)
        frame_botones.pack(fill="x", pady=(10, 4))
 
        def validar_y_guardar():
            errores = []
            if not entry_nombre.get().strip():
                errores.append("• Nombre completo")
            if combo_doc.get() == "":
                errores.append("• Tipo de documento")
            if not entry_numdoc.get().strip():
                errores.append("• Número de documento")
            if not entry_fecha.get().strip() or entry_fecha.get() == "dd/mm/aaaa":
                errores.append("• Fecha de nacimiento")
            if var_genero.get() == "":
                errores.append("• Género")
            if listbox_ciudad.curselection() == ():
                errores.append("• Ciudad de residencia")
            if not entry_direccion.get().strip():
                errores.append("• Dirección")
 
            if errores:
                lbl_estado_reg.config(
                    text="⚠  Faltan campos obligatorios:\n" + "  ".join(errores),
                    fg=self.COLOR_ADVERTENCIA,
                    bg=self.COLOR_FONDO
                )
                return
 
            # Armar registro
            ciudad_sel = listbox_ciudad.get(listbox_ciudad.curselection()[0]).strip()
            servicios_sel = [s for s, v in vars_servicios if v.get()]
            cliente = {
                "nombre": entry_nombre.get().strip(),
                "tipo_doc": combo_doc.get(),
                "num_doc": entry_numdoc.get().strip(),
                "fecha_nac": entry_fecha.get().strip(),
                "genero": var_genero.get(),
                "prioridad": var_prioridad.get(),
                "servicios": servicios_sel,
                "ciudad": ciudad_sel,
                "direccion": entry_direccion.get().strip(),
                "observaciones": txt_obs.get("1.0", "end").strip()
            }
            self.almacenamiento_clientes.append(cliente)
 
            lbl_estado_reg.config(
                text=f"✔  Cliente '{cliente['nombre']}' registrado exitosamente. "
                     f"Total en sistema: {len(self.almacenamiento_clientes)}",
                fg=self.COLOR_EXITO,
                bg=self.COLOR_FONDO
            )
            self.ventana.after(2000, self.mostrar_login)
 
        # Botón GUARDAR
        btn_guardar = Ventana.Button(
            frame_botones, text="✔  GUARDAR REGISTRO",
            command=validar_y_guardar,
            bg=self.COLOR_EXITO, fg="#0a1a0a",
            font=self.FUENTE_BOTON,
            relief="flat", bd=0, cursor="hand2",
            activebackground="#00ff8c",
            activeforeground="#0a1a0a",
            pady=10
        )
        btn_guardar.pack(side="right", padx=(8, 0), fill="x", expand=True)
 
        # Botón CANCELAR
        btn_cancelar = Ventana.Button(
            frame_botones, text="✕  CANCELAR",
            command=self.mostrar_login,
            bg=self.COLOR_PELIGRO, fg="white",
            font=self.FUENTE_BOTON,
            relief="flat", bd=0, cursor="hand2",
            activebackground="#ff8080",
            activeforeground="white",
            pady=10
        )
        btn_cancelar.pack(side="right", fill="x", expand=True)
 
        # ── Barra de estado inferior ──────────────────────────
        Ventana.Frame(frame_form, bg=self.COLOR_BORDE, height=1).pack(fill="x", pady=(12, 4))
        Ventana.Label(
            frame_form,
            text=f"Clientes registrados en esta sesión: {len(self.almacenamiento_clientes)}",
            bg=self.COLOR_FONDO, fg=self.COLOR_TEXTO_SEC,
            font=self.FUENTE_PEQUEÑA
        ).pack(anchor="e")