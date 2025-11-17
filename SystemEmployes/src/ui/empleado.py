from utils.common import tk, ttk, messagebox
from utils.model import Empleado as EmpleadoModel, Proyecto


def _crear_entry_etiquetado(padre, texto_etiqueta, fila, defecto=""):
    ttk.Label(padre, text=texto_etiqueta).grid(column=0, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada = ttk.Entry(padre)
    entrada.grid(column=1, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada.insert(0, defecto)
    return entrada


def agregar_empleado(app):
    ventana = tk.Toplevel(app)
    ventana.title("Crear Empleado")
    ventana.transient(app)
    ventana.grab_set()

    entrada_nombre = _crear_entry_etiquetado(ventana, "Nombre:", 0)
    entrada_apellido = _crear_entry_etiquetado(ventana, "Apellido:", 1)
    entrada_email = _crear_entry_etiquetado(ventana, "Email:", 2)
    entrada_telefono = _crear_entry_etiquetado(ventana, "Teléfono:", 3)
    entrada_salario = _crear_entry_etiquetado(ventana, "Salario:", 4, defecto="0")

    def enviar():
        nombre = entrada_nombre.get().strip()
        apellido = entrada_apellido.get().strip()
        email = entrada_email.get().strip()
        telefono = entrada_telefono.get().strip()
        try:
            salario = float(entrada_salario.get())
        except Exception:
            messagebox.showwarning("Validación", "Salario inválido.", parent=ventana)
            return

        if not nombre or not apellido:
            messagebox.showwarning("Validación", "Nombre y apellido son obligatorios.", parent=ventana)
            return
        try:
            EmpleadoModel(app.db).crearEmpleado(nombre, apellido, email=email, telefono=telefono, salario=salario)
            messagebox.showinfo("Éxito", "Empleado creado.", parent=ventana)
            ventana.destroy()
            try:
                app.refrescar_empleados()
            except Exception:
                pass
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=ventana)

    ttk.Button(ventana, text="Enviar", command=enviar).grid(column=0, row=6, columnspan=2, pady=10)


def refrescar_empleados(tree, db):
    for child in tree.get_children():
        tree.delete(child)

    empleados = EmpleadoModel(db).verTodosConRelaciones()
    for fila in empleados:
        try:
            id_ = fila[0]
            nombre = fila[1]
            apellido = fila[2]
            departamento = fila[3] or ""
            proyectos = fila[4] or ""
            salario = fila[5] if fila[5] is not None else ""
            email = fila[6] or ""
            telefono = fila[7] or ""
            tree.insert('', 'end', values=(id_, nombre, apellido, departamento, proyectos, salario, email, telefono))
        except Exception:
            continue


def asignarEmpleadoAProyecto(app):
    sel = app.tree_empleados.selection()
    if not sel:
        messagebox.showwarning("Validación", "Seleccione primero un empleado en la pestaña 'Empleados'.")
        return
    fila = app.tree_empleados.item(sel[0], 'values')
    empleado_id = int(fila[0])

    ventana = tk.Toplevel(app)
    ventana.title("Asignar Empleado a Proyecto")
    ventana.transient(app)
    ventana.grab_set()

    proyectos = Proyecto(app.db).verTodos()
    ttk.Label(ventana, text="Proyecto:").grid(row=0, column=0, padx=6, pady=6, sticky=tk.W)
    cb_proyecto = ttk.Combobox(ventana, state="readonly", width=40)
    cb_proyecto['values'] = [f"{p[0]} - {p[1]}" for p in proyectos]
    cb_proyecto.grid(row=0, column=1, padx=6, pady=6)

    def enviar():
        if not cb_proyecto.get():
            messagebox.showwarning("Validación", "Seleccione un proyecto.", parent=ventana)
            return
        proyecto_id = int(cb_proyecto.get().split(' - ')[0])
        try:
            EmpleadoModel(app.db).asignarProyecto(empleado_id, proyecto_id)
            messagebox.showinfo("Éxito", "Empleado asignado al proyecto.", parent=ventana)
            ventana.destroy()
            try:
                app.refrescar_empleados()
            except Exception:
                pass
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=ventana)

    ttk.Button(ventana, text="Asignar", command=enviar).grid(row=1, column=0, columnspan=2, pady=10)


def asignarEmpleadoADepartamento(app):
    sel = app.tree_empleados.selection()
    if not sel:
        messagebox.showwarning("Validación", "Seleccione primero un empleado en la pestaña 'Empleados'.")
        return
    fila = app.tree_empleados.item(sel[0], 'values')
    empleado_id = int(fila[0])

    ventana = tk.Toplevel(app)
    ventana.title("Asignar Empleado a Departamento")
    ventana.transient(app)
    ventana.grab_set()

    # Import here to avoid circular import at module import time
    from SystemEmployes.src.models.Models import Departamento as DepartamentoModel

    departamentos = DepartamentoModel(app.db).verTodos()
    ttk.Label(ventana, text="Departamento:").grid(row=0, column=0, padx=6, pady=6, sticky=tk.W)
    cb_departamento = ttk.Combobox(ventana, state="readonly", width=40)
    cb_departamento['values'] = [f"{d[0]} - {d[1]}" for d in departamentos]
    cb_departamento.grid(row=0, column=1, padx=6, pady=6)

    def enviar():
        if not cb_departamento.get():
            messagebox.showwarning("Validación", "Seleccione un departamento.", parent=ventana)
            return
        departamento_id = int(cb_departamento.get().split(' - ')[0])
        try:
            EmpleadoModel(app.db).asignarDepartamento(empleado_id, departamento_id)
            messagebox.showinfo("Éxito", "Empleado asignado al departamento.", parent=ventana)
            ventana.destroy()
            try:
                app.refrescar_empleados()
            except Exception:
                pass
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=ventana)

    ttk.Button(ventana, text="Asignar", command=enviar).grid(row=1, column=0, columnspan=2, pady=10)
