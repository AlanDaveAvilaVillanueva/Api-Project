from utils.common import tk, ttk, messagebox
from utils.model import Departamento as DepartamentoModel


def _crear_entry_etiquetado(padre, texto_etiqueta, fila, defecto=""):
    ttk.Label(padre, text=texto_etiqueta).grid(column=0, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada = ttk.Entry(padre)
    entrada.grid(column=1, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada.insert(0, defecto)
    return entrada


def agregar_departamento(app):
    ventana = tk.Toplevel(app)
    ventana.title("Crear Departamento")
    ventana.transient(app)
    ventana.grab_set()

    entrada_nombre = _crear_entry_etiquetado(ventana, "Nombre:", 0)
    entrada_gerente = _crear_entry_etiquetado(ventana, "Manager:", 1)

    def enviar():
        nombre = entrada_nombre.get().strip()
        gerente = entrada_gerente.get().strip() or None
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio.", parent=ventana)
            return
        try:
            DepartamentoModel(app.db).crearDepartamento(nombre, gerente=gerente)
            messagebox.showinfo("Éxito", "Departamento creado.", parent=ventana)
            ventana.destroy()
            try:
                app.refrescar_departamentos()
            except Exception:
                pass
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=ventana)

    ttk.Button(ventana, text="Enviar", command=enviar).grid(column=0, row=3, columnspan=2, pady=10)


def refrescar_departamentos(tree, db):
    for child in tree.get_children():
        tree.delete(child)

    departamentos = DepartamentoModel(db).verTodos()
    for fila in departamentos:
        try:
            id_ = fila[0]
            nombre = fila[1]
            manager = fila[2] if len(fila) > 2 else ""
            tree.insert('', 'end', values=(id_, nombre, manager))
        except Exception:
            continue
