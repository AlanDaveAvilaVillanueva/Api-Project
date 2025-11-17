from utils.common import tk, ttk, messagebox
from auth.auth_service import AuthService


def show_login():
    """Muestra una ventana de login y devuelve el usuario autenticado o None.

    Uso:
        usuario = show_login()
        if usuario:
            # autenticado
    """
    root = tk.Tk()
    root.title("Login - Sistema de Gestión de Empleados")
    root.geometry("400x220")
    root.resizable(False, False)

    frm = ttk.Frame(root, padding=16)
    frm.pack(fill=tk.BOTH, expand=True)

    ttk.Label(frm, text="Usuario:").grid(row=0, column=0, sticky=tk.W, pady=6)
    ent_user = ttk.Entry(frm, width=30)
    ent_user.grid(row=0, column=1, pady=6)

    ttk.Label(frm, text="Contraseña:").grid(row=1, column=0, sticky=tk.W, pady=6)
    ent_pw = ttk.Entry(frm, show="*", width=30)
    ent_pw.grid(row=1, column=1, pady=6)

    def intentar_login():
        usuario = ent_user.get().strip()
        contrasena = ent_pw.get().strip()

        if not usuario or not contrasena:
            messagebox.showwarning("Validación", "Ingrese usuario y contraseña.", parent=root)
            return

        ok, user = AuthService.login(usuario, contrasena)
        if not ok:
            messagebox.showerror("Error", "Usuario o contraseña incorrectos.", parent=root)
            return

        # Guardar el usuario en el root para recuperarlo después
        root.authenticated_user = user
        root.destroy()

    def show_register():
        ventana = tk.Toplevel(root)
        ventana.title("Registrar usuario")
        ventana.transient(root)
        ventana.grab_set()

        ttk.Label(ventana, 
                  text="Usuario:").grid(row=0, 
                                        column=0, 
                                        sticky=tk.W, 
                                        padx=6, 
                                        pady=6)
        
        e_user = ttk.Entry(ventana, 
                           width=30)
        e_user.grid(row=0, 
                    column=1, 
                    padx=6, 
                    pady=6)

        ttk.Label(ventana, 
                  text="Contraseña:").grid(row=1, 
                                           column=0, 
                                           sticky=tk.W, 
                                           padx=6, 
                                           pady=6)
        e_pw = ttk.Entry(ventana, 
                         show="*", 
                         width=30)
        e_pw.grid(row=1, column=1, padx=6, pady=6)

        ttk.Label(ventana, text="Repetir contraseña:").grid(row=2, column=0, sticky=tk.W, padx=6, pady=6)
        e_pw2 = ttk.Entry(ventana, show="*", width=30)
        e_pw2.grid(row=2, column=1, padx=6, pady=6)

        ttk.Label(ventana, text="Rol:").grid(row=3, column=0, sticky=tk.W, padx=6, pady=6)
        cb_rol = ttk.Combobox(ventana, state="readonly", values=["user", "admin"], width=27)
        cb_rol.grid(row=3, column=1, padx=6, pady=6)
        cb_rol.set("user")

        def intentar_registrar():
            usern = e_user.get().strip()
            pw = e_pw.get().strip()
            pw2 = e_pw2.get().strip()
            rol = cb_rol.get().strip() or "user"

            if not usern or not pw:
                messagebox.showwarning("Validación", "Usuario y contraseña son obligatorios.", parent=ventana)
                return
            if pw != pw2:
                messagebox.showwarning("Validación", "Las contraseñas no coinciden.", parent=ventana)
                return
            try:
                AuthService.register(usern, pw, rol=rol)
                messagebox.showinfo("Éxito", "Usuario registrado correctamente.", parent=ventana)
                ventana.destroy()
            except Exception as e:
                messagebox.showerror("Error", f"No se pudo registrar el usuario:\n{e}", parent=ventana)

        ttk.Button(ventana, text="Registrar", command=intentar_registrar).grid(row=4, column=0, columnspan=2, pady=10)

    btn_login = ttk.Button(frm, text="Iniciar sesión", command=intentar_login)
    btn_registrar = ttk.Button(frm, text="Registrar", command=show_register)
    btn_login.grid(row=3, column=0, padx=(0, 6), pady=(12, 0), sticky=tk.EW)
    btn_registrar.grid(row=3, column=1, pady=(12, 0), sticky=tk.EW)

    root.bind('<Return>', lambda event: intentar_login())

    root.mainloop()

    return getattr(root, 'authenticated_user', None)
