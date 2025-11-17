from utils.common import tk, ttk, messagebox
from utils.model import Proyecto as ProyectoModel


def _crear_entry_etiquetado(padre, texto_etiqueta, fila, defecto=""):
    ttk.Label(padre, text=texto_etiqueta).grid(column=0, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada = ttk.Entry(padre)
    entrada.grid(column=1, row=fila, padx=6, pady=6, sticky=tk.W)
    entrada.insert(0, defecto)
    return entrada


def agregar_proyecto(app):
    ventana = tk.Toplevel(app)
    ventana.title("Crear Proyecto")
    ventana.transient(app)
    ventana.grab_set()

    entrada_nombre = _crear_entry_etiquetado(ventana, "Nombre:", 0)
    entrada_desc = _crear_entry_etiquetado(ventana, "Descripción:", 1)
    entrada_fecha = _crear_entry_etiquetado(ventana, "Fecha inicio (YYYY-MM-DD):", 2, defecto="")

    def enviar():
        nombre = entrada_nombre.get().strip()
        descripcion = entrada_desc.get().strip()
        fecha = entrada_fecha.get().strip() or None
        if not nombre:
            messagebox.showwarning("Validación", "El nombre es obligatorio.", parent=ventana)
            return
        try:
            ProyectoModel(app.db).crearProyecto(nombre, descripcion=descripcion, fecha_inicio=fecha)
            messagebox.showinfo("Éxito", "Proyecto creado.", parent=ventana)
            ventana.destroy()
            try:
                app.refrescar_proyectos()
            except Exception:
                pass
        except Exception as e:
            messagebox.showerror("Error", str(e), parent=ventana)

    ttk.Button(ventana, text="Enviar", command=enviar).grid(column=0, row=4, columnspan=2, pady=10)


def refrescar_proyectos(tree, db):
    for child in tree.get_children():
        tree.delete(child)

    proyectos = ProyectoModel(db).verTodos()
    for fila in proyectos:
        try:
            id_ = fila[0]
            nombre = fila[1]
            fecha = fila[2] if len(fila) > 2 else ""
            tree.insert('', 'end', values=(id_, nombre, fecha))
        except Exception:
            continue
