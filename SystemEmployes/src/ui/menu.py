from utils.common import tk, ttk, messagebox
from database import conexionDB
from ui.empleado import agregar_empleado, refrescar_empleados as refrescar_empleados_ui, asignarEmpleadoAProyecto, asignarEmpleadoADepartamento
from ui.departamento import agregar_departamento, refrescar_departamentos as refrescar_departamentos_ui
from ui.proyecto import agregar_proyecto, refrescar_proyectos as refrescar_proyectos_ui
from ui.indicador import consultar_indicador

class App(tk.Tk):
	"""Pantalla principal que contiene el sidebar (no cambia)."""
	def __init__(self):
		super().__init__()
		self.db = conexionDB()
		self.title("Sistema de Gestión de Empleados")
		self.geometry("1400x600")
		self._setup_ui()

	def _setup_ui(self):
		estilo = ttk.Style(self)
		try:
			estilo.theme_use('clam')
		except Exception:
			pass
		estilo.configure('Header.TLabel', font=('Segoe UI', 16, 'bold'))
		estilo.configure('Panel.TFrame', background='#f7f7f7')
		estilo.configure('Accent.TButton', foreground='white', background='#0078d7', font=('Segoe UI', 10, 'bold'))

		cabecera = ttk.Frame(self, padding=(12, 8))
		cabecera.pack(fill=tk.X)
		ttk.Label(cabecera, text='Sistema de Gestión de Empleados', style='Header.TLabel').pack(side=tk.LEFT)

		principal = ttk.Frame(self)
		principal.pack(fill=tk.BOTH, expand=True)

		panel_control = ttk.Frame(principal, width=220, padding=(8, 8), style='Panel.TFrame')
		panel_control.pack(side=tk.LEFT, fill=tk.Y)

		panel_contenido = ttk.Frame(principal, padding=(8, 8))
		panel_contenido.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

		ttk.Button(panel_control, text='Agregar Empleado', style='Accent.TButton', command=lambda: agregar_empleado(self)).pack(fill=tk.X, pady=(4, 8))
		ttk.Button(panel_control, text='Agregar Departamento', style='Accent.TButton', command=lambda: agregar_departamento(self)).pack(fill=tk.X, pady=(0, 8))
		ttk.Button(panel_control, text='Agregar Proyecto', style='Accent.TButton', command=lambda: agregar_proyecto(self)).pack(fill=tk.X, pady=(0, 8))
		ttk.Separator(panel_control, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=6)

		ttk.Button(panel_control, text='Asignar seleccionado → Proyecto', style='Accent.TButton', command=lambda: asignarEmpleadoAProyecto(self)).pack(fill=tk.X, pady=(0, 8))
		ttk.Button(panel_control, text='Asignar seleccionado → Departamento', style='Accent.TButton', command=lambda: asignarEmpleadoADepartamento(self)).pack(fill=tk.X, pady=(0, 8))
		ttk.Separator(panel_control, orient=tk.HORIZONTAL).pack(fill=tk.X, pady=6)
		ttk.Button(panel_control, text='Consultar Indicador (API)', style='Accent.TButton', command=lambda: consultar_indicador(self)).pack(fill=tk.X, pady=(0, 8))

		pestanias = ttk.Notebook(panel_contenido)
		pestanias.pack(fill=tk.BOTH, expand=True)

		self.tab_emp = ttk.Frame(pestanias)
		self.tab_dept = ttk.Frame(pestanias)
		self.tab_proj = ttk.Frame(pestanias)
		self.tab_ind = ttk.Frame(pestanias)

		pestanias.add(self.tab_emp, text="Empleados")
		pestanias.add(self.tab_dept, text="Departamentos")
		pestanias.add(self.tab_proj, text="Proyectos")
		pestanias.add(self.tab_ind, text="Indicadores")

		def crear_tabla(padre, columnas, encabezados):
			tabla = ttk.Treeview(padre, columns=columnas, show='headings')
			for columna, enc in zip(columnas, encabezados):
				tabla.heading(columna, text=enc)
				tabla.column(columna, width=120, anchor=tk.W)
			tabla.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)
			return tabla

		self.tree_empleados = crear_tabla(
			self.tab_emp,
			('id', 'nombre', 'apellido', 'departamento', 'proyectos', 'salario', 'email', 'telefono'),
			('ID', 'Nombre', 'Apellido', 'Departamento', 'Proyectos', 'Salario', 'Email', 'Teléfono'),
		)
		self.tree_empleados.configure(selectmode='browse')

		self.tree_departamentos = crear_tabla(self.tab_dept, ('id', 'nombre', 'manager'), ('ID', 'Nombre', 'Manager'))
		self.tree_proyectos = crear_tabla(self.tab_proj, ('id', 'nombre', 'fecha_inicio'), ('ID', 'Nombre', 'Fecha inicio'))

		# Frame para indicadores con instrucciones
		frame_indicadores = ttk.Frame(self.tab_ind, padding=20)
		frame_indicadores.pack(fill=tk.BOTH, expand=True)
		
		ttk.Label(frame_indicadores, text="Consulta de Indicadores Económicos", font=('Segoe UI', 14, 'bold')).pack(pady=10)
		
		info_text = """Haz clic en el botón 'Consultar Indicador (API)' en el panel de control para:

• Consultar indicadores económicos (UF, IVP, UTM, IPC, DÓLAR, EURO)
• Obtener el último valor disponible
• Consultar valores por fecha específica
• Consultar rangos de fechas

Reglas de consulta:
• UF, IVP, UTM → se consultan por año
• IPC → se consulta como mensual con serie reciente
• DÓLAR, EURO → diarios (serie reciente si el rango es corto; por año si es largo)
• IPC y UTM → el rango se adapta siempre al mes completo del date_from"""
		
		ttk.Label(frame_indicadores, text=info_text, justify=tk.LEFT, wraplength=400).pack(anchor=tk.W, pady=10)

		try:
			self.refrescar_empleados()
			self.refrescar_departamentos()
			self.refrescar_proyectos()
		except Exception:
			pass

	# Métodos que delegan a los módulos específicos
	def refrescar_empleados(self):
		refrescar_empleados_ui(self.tree_empleados, self.db)

	def refrescar_departamentos(self):
		refrescar_departamentos_ui(self.tree_departamentos, self.db)

	def refrescar_proyectos(self):
		refrescar_proyectos_ui(self.tree_proyectos, self.db)

