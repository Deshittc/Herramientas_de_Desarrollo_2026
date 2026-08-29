"""Entidades principales del sistema de biblioteca."""


class Libro:
    def __init__(self, titulo: str, autor: str, isbn: str) -> None:
        self.titulo = titulo
        self.autor = autor
        self.isbn = isbn
        self.disponible = True

    def __str__(self) -> str:
        estado = "disponible" if self.disponible else "prestado"
        return f"{self.titulo} — {self.autor} ({self.isbn}) [{estado}]"


class Usuario:
    def __init__(self, nombre: str, codigo: str) -> None:
        self.nombre = nombre
        self.codigo = codigo

    def __str__(self) -> str:
        return f"{self.nombre} ({self.codigo})"
