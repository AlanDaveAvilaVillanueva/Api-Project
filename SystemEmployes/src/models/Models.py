# ======================================================
# CLASES MODELO (HERENCIA, ENCAPSULAMIENTO Y POLIMORFISMO)
# ======================================================
from utils.model import BaseModel
from utils.common import sql, datetime

class Departamento(BaseModel):
    nombre_tabla = "Departamento"

    def crearDepartamento(self, nombre, gerente=None):
        if not nombre:
            raise ValueError("El nombre es obligatorio.")
        try:
            # La columna en la tabla se llama 'manager'
            self.crear(nombre=nombre.strip(), manager=gerente)
        except sql.IntegrityError:
            raise ValueError("Ya existe un departamento con ese nombre.")

    def actualizar(self, id_, nombre, gerente):
        # Actualizar usando la columna 'manager'
        self._db.execute("UPDATE Departamento SET nombre=?, manager=? WHERE id=?", (nombre, gerente, id_))


class Proyecto(BaseModel):
    nombre_tabla = "Proyecto"

    def crearProyecto(self, nombre, descripcion="", fecha_inicio=None):
        if not nombre:
            raise ValueError("El nombre es obligatorio.")
        sd = fecha_inicio or datetime.date.today().isoformat()
        self.crear(nombre=nombre.strip(), descripcion=descripcion, fecha_inicio=sd)

    def actualizar(self, id_, nombre, descripcion, fecha_inicio):
        self._db.execute(
            "UPDATE Proyecto SET nombre=?, descripcion=?, fecha_inicio=? WHERE id=?",
            (nombre, descripcion, fecha_inicio, id_),
        )


class Empleado(BaseModel):
    nombre_tabla = "Empleado"

    def crearEmpleado(self, nombre, apellido, email="", telefono="", salario=0, departamento_id=None):
        if not nombre or not apellido:
            raise ValueError("Nombre y apellido son obligatorios.")
        sd = datetime.date.today().isoformat()
        self._db.execute(
            """INSERT INTO Empleado 
               (nombre, apellido, email, telefono, fecha_inicio, salario, departamento_id)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (nombre, apellido, email, telefono, sd, salario, departamento_id),
        )

    def actualizar(self, id_, nombre, apellido, email, telefono, salario, departamento_id):
        self._db.execute(
            """UPDATE Empleado SET nombre=?, apellido=?, email=?, telefono=?, salario=?, departamento_id=? WHERE id=?""",
            (nombre, apellido, email, telefono, salario, departamento_id, id_),
        )

    def asignarDepartamento(self, empleado_id, departamento_id):
        self._db.execute("UPDATE Empleado SET departamento_id=? WHERE id=?", (departamento_id, empleado_id))

    def asignarProyecto(self, empleado_id, proyecto_id):
        try:
            # Tabla correcta: Proyecto_Empleados
            self._db.execute(
                "INSERT INTO Proyecto_Empleados (empleado_id, proyecto_id, asignado) VALUES (?, ?, ?)",
                (empleado_id, proyecto_id, datetime.date.today().isoformat()),
            )
        except sql.IntegrityError:
            raise ValueError("Empleado ya asignado a este proyecto.")

    def verTodosConRelaciones(self):
        """Devuelve una lista de empleados junto con su departamento, proyectos, salario, email y teléfono.

        Devuelve tuplas en el orden:
        (id, nombre, apellido, departamento_nombre, proyectos_concat, salario, email, telefono)
        """
        sql_stmt = (
            "SELECT e.id, e.nombre, e.apellido, d.nombre as departamento, "
            "GROUP_CONCAT(p.nombre, ', ') as proyectos, e.salario, e.email, e.telefono "
            "FROM Empleado e "
            "LEFT JOIN Departamento d ON e.departamento_id = d.id "
            "LEFT JOIN Proyecto_Empleados pe ON pe.empleado_id = e.id "
            "LEFT JOIN Proyecto p ON pe.proyecto_id = p.id "
            "GROUP BY e.id, e.nombre, e.apellido, d.nombre, e.salario, e.email, e.telefono"
        )
        return self._db.fetchall(sql_stmt)


class TiempoInicio(BaseModel):
    nombre_tabla = "TiempoInicio"

    def crearInicio(self, empleado_id, proyecto_id, date, hours, descripcion):
        if float(hours) <= 0:
            raise ValueError("Las horas deben ser mayores a 0.")
        # Mapear a los nombres de columna que existen en la BD
        self.crear(
            empleado_id=empleado_id,
            proyecto_id=proyecto_id,
            fecha_inicio=date,
            horas=float(hours),
            descripcion=descripcion,
        )
