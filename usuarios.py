"""Registro de usuarios de la biblioteca."""

from modelos import Usuario


class RegistroUsuarios:
    def __init__(self) -> None:
        self.usuarios: dict[str, Usuario] = {}

    def registrar(self, usuario: Usuario) -> bool:
        if usuario.codigo in self.usuarios:
            return False
        self.usuarios[usuario.codigo] = usuario
        return True

    def buscar(self, codigo: str) -> Usuario | None:
        return self.usuarios.get(codigo)

    def listar(self) -> list[Usuario]:
        return list(self.usuarios.values())
