"""Control de préstamos y devoluciones."""

from catalogo import Catalogo
from usuarios import RegistroUsuarios


class GestorPrestamos:
    def __init__(self, catalogo: Catalogo, usuarios: RegistroUsuarios) -> None:
        self.catalogo = catalogo
        self.usuarios = usuarios
        self.prestamos: dict[str, str] = {}

    def prestar(self, isbn: str, codigo_usuario: str) -> tuple[bool, str]:
        libro = self.catalogo.buscar_por_isbn(isbn)
        if libro is None:
            return False, "El libro no existe."
        if self.usuarios.buscar(codigo_usuario) is None:
            return False, "El usuario no existe."
        if not libro.disponible:
            return False, "El libro ya está prestado."
        libro.disponible = False
        self.prestamos[isbn] = codigo_usuario
        return True, "Préstamo registrado."

    def devolver(self, isbn: str) -> tuple[bool, str]:
        libro = self.catalogo.buscar_por_isbn(isbn)
        if libro is None or isbn not in self.prestamos:
            return False, "No hay un préstamo activo para ese libro."
        libro.disponible = True
        del self.prestamos[isbn]
        return True, "Devolución registrada."
