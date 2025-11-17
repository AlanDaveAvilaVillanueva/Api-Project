from utils.common import tk, ttk, messagebox
from api.api_client import get_indicador
from models.Indicador import Indicador
from datetime import datetime, timedelta


def consultar_indicador(app):
    """Abre una ventana para consultar indicadores de la API."""
    ventana = tk.Toplevel(app)
    ventana.title("Consultar Indicador")
    ventana.transient(app)
    ventana.grab_set()
    ventana.geometry("600x850")  # <-- Aumenté ligeramente el alto

    # Indicadores disponibles
    indicadores_disponibles = {
        "UF": {"tipo": "anual", "nombre": "Unidad de Fomento"},
        "IVP": {"tipo": "anual", "nombre": "Índice de Valor Promedio"},
        "UTM": {"tipo": "anual", "nombre": "Unidad Tributaria Mensual"},
        "IPC": {"tipo": "mensual", "nombre": "Índice de Precios al Consumidor"},
        "DOLAR": {"tipo": "diario", "nombre": "Dólar Observado"},
        "EURO": {"tipo": "diario", "nombre": "Euro"},
    }

    # Selección de indicador
    frame_selector = ttk.LabelFrame(ventana, text="Seleccionar Indicador", padding=10)
    frame_selector.pack(fill=tk.X, padx=10, pady=10)

    ttk.Label(frame_selector, text="Indicador:").pack(side=tk.LEFT, padx=5)
    cb_indicador = ttk.Combobox(frame_selector, state="readonly", width=30)
    cb_indicador['values'] = [f"{cod} - {data['nombre']}" for cod, data in indicadores_disponibles.items()]
    cb_indicador.pack(side=tk.LEFT, padx=5)

    # Frame - Tipo de consulta
    frame_tipo = ttk.LabelFrame(ventana, text="Tipo de Consulta", padding=10)
    frame_tipo.pack(fill=tk.X, padx=10, pady=10)

    var_tipo = tk.StringVar(value="ultimo")
    ttk.Radiobutton(frame_tipo, text="Último valor disponible", variable=var_tipo, value="ultimo").pack(anchor=tk.W)
    ttk.Radiobutton(frame_tipo, text="Fecha específica", variable=var_tipo, value="fecha").pack(anchor=tk.W)
    ttk.Radiobutton(frame_tipo, text="Rango de fechas", variable=var_tipo, value="rango").pack(anchor=tk.W)

    # Frame - Entrada de fechas
    frame_fechas = ttk.LabelFrame(ventana, text="Fechas", padding=10)
    frame_fechas.pack(fill=tk.X, padx=10, pady=10)

    ttk.Label(frame_fechas, text="Fecha (YYYY-MM-DD):").grid(row=0, column=0, sticky=tk.W, padx=5, pady=5)
    entrada_fecha = ttk.Entry(frame_fechas, width=20)
    entrada_fecha.grid(row=0, column=1, padx=5, pady=5)

    ttk.Label(frame_fechas, text="Desde (YYYY-MM-DD):").grid(row=1, column=0, sticky=tk.W, padx=5, pady=5)
    entrada_desde = ttk.Entry(frame_fechas, width=20)
    entrada_desde.grid(row=1, column=1, padx=5, pady=5)

    ttk.Label(frame_fechas, text="Hasta (YYYY-MM-DD):").grid(row=2, column=0, sticky=tk.W, padx=5, pady=5)
    entrada_hasta = ttk.Entry(frame_fechas, width=20)
    entrada_hasta.grid(row=2, column=1, padx=5, pady=5)

    # Frame - Resultados
    frame_resultados = ttk.LabelFrame(ventana, text="Resultados", padding=10)
    frame_resultados.pack(fill=tk.BOTH, expand=False, padx=10, pady=10)  # <-- expand=False evita que tape los botones

    text_resultados = tk.Text(frame_resultados, height=15, width=70, wrap=tk.WORD, font=('Courier', 10))
    text_resultados.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    scrollbar = ttk.Scrollbar(frame_resultados, orient=tk.VERTICAL, command=text_resultados.yview)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    text_resultados.config(yscrollcommand=scrollbar.set, state=tk.DISABLED)

    def actualizar_visibilidad_campos():
        """Actualiza qué campos de fecha están habilitados según el tipo de consulta."""
        tipo = var_tipo.get()
        entrada_fecha.config(state=tk.NORMAL if tipo == "fecha" else tk.DISABLED)
        entrada_desde.config(state=tk.NORMAL if tipo == "rango" else tk.DISABLED)
        entrada_hasta.config(state=tk.NORMAL if tipo == "rango" else tk.DISABLED)

    var_tipo.trace("w", lambda *args: actualizar_visibilidad_campos())
    actualizar_visibilidad_campos()

    def limpiar_resultados():
        """Limpia el área de resultados."""
        text_resultados.config(state=tk.NORMAL)
        text_resultados.delete("1.0", tk.END)
        text_resultados.config(state=tk.DISABLED)

    def consultar():
        """Consulta el indicador según los parámetros seleccionados."""
        if not cb_indicador.get():
            messagebox.showwarning("Validación", "Seleccione un indicador.", parent=ventana)
            return

        codigo = cb_indicador.get().split(' - ')[0]
        tipo_consulta = var_tipo.get()

        try:
            fecha_from = None
            fecha_to = None

            if tipo_consulta == "ultimo":
                resultado = get_indicador(codigo)
            elif tipo_consulta == "fecha":
                fecha = entrada_fecha.get().strip()
                if not fecha:
                    messagebox.showwarning("Validación", "Ingrese una fecha.", parent=ventana)
                    return
                resultado = get_indicador(codigo, fecha=fecha)
            elif tipo_consulta == "rango":
                fecha_from = entrada_desde.get().strip()
                fecha_to = entrada_hasta.get().strip()
                if not fecha_from or not fecha_to:
                    messagebox.showwarning("Validación", "Ingrese ambas fechas.", parent=ventana)
                    return

                if codigo in ["IPC", "UTM"]:
                    fecha_from = adaptar_fecha_inicio_mes(fecha_from)

                resultado = get_indicador(codigo, start=fecha_from, end=fecha_to)

            # Mostrar resultados
            text_resultados.config(state=tk.NORMAL)
            text_resultados.delete("1.0", tk.END)

            if "serie" in resultado:
                text_resultados.insert(tk.END, f"Indicador: {resultado.get('nombre', codigo)}\n")
                text_resultados.insert(tk.END, f"Código: {resultado.get('codigo', codigo)}\n")
                text_resultados.insert(tk.END, "-" * 50 + "\n\n")

                for item in resultado["serie"]:
                    fecha_str = item.get("fecha", "N/A")
                    valor_str = item.get("valor", "N/A")
                    text_resultados.insert(tk.END, f"Fecha: {fecha_str}\n")
                    text_resultados.insert(tk.END, f"Valor: {valor_str}\n")
                    text_resultados.insert(tk.END, "-" * 30 + "\n")
            else:
                import json
                text_resultados.insert(tk.END, json.dumps(resultado, indent=2, ensure_ascii=False))

            text_resultados.config(state=tk.DISABLED)
            messagebox.showinfo("Éxito", "Consulta completada.", parent=ventana)

        except Exception as e:
            messagebox.showerror("Error", f"Error en la consulta: {str(e)}", parent=ventana)
            text_resultados.config(state=tk.NORMAL)
            text_resultados.delete("1.0", tk.END)
            text_resultados.insert(tk.END, f"Error: {str(e)}")
            text_resultados.config(state=tk.DISABLED)

    # Frame botones
    frame_botones = ttk.Frame(ventana)
    frame_botones.pack(fill=tk.X, padx=10, pady=15)

    style = ttk.Style()
    style.configure('Accent.TButton', font=('Segoe UI', 10, 'bold'))
    style.configure('Secondary.TButton', font=('Segoe UI', 9))
    
    ttk.Button(frame_botones, text="Buscar", command=consultar, style='Accent.TButton', width=15).pack(side=tk.LEFT, padx=8)
    ttk.Button(frame_botones, text="Limpiar", command=limpiar_resultados, style='Secondary.TButton', width=15).pack(side=tk.LEFT, padx=8)
    ttk.Button(frame_botones, text="Salir", command=ventana.destroy, style='Secondary.TButton', width=15).pack(side=tk.RIGHT, padx=8)


def adaptar_fecha_inicio_mes(fecha_str):
    """
    Adapta una fecha al primer día del mes.
    Para IPC y UTM, el rango debe ajustarse al mes completo.
    """
    try:
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d")
        fecha_adaptada = fecha.replace(day=1)
        return fecha_adaptada.strftime("%Y-%m-%d")
    except Exception:
        return fecha_str
