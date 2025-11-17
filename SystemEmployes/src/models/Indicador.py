class Indicador:
    def __init__(self, codigo, nombre, fecha, valor):
        self.codigo = codigo
        self.nombre = nombre
        self.fecha = fecha
        self.valor = valor

    @classmethod
    def from_json(cls, data):
        item = data["serie"][0]
        return cls(
            codigo=data["codigo"],
            nombre=data["nombre"],
            fecha=item["fecha"],
            valor=item["valor"]
        )

    def to_dict(self):
        return {
            "codigo": self.codigo,
            "nombre": self.nombre,
            "fecha": self.fecha,
            "valor": self.valor
        }