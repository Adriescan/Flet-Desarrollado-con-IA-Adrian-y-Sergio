"""Componente reutilizable: título y descripción de una pantalla."""

import flet as ft


class EncabezadoSeccion:
    """Cabecera común para todas las pantallas del panel."""

    def __init__(self, titulo: str, descripcion: str):
        """Guarda los textos que se mostrarán."""
        self.titulo = titulo
        self.descripcion = descripcion

    def construir(self) -> ft.Column:
        """Devuelve una columna con el título y la descripción."""
        return ft.Column(
            spacing=4,
            controls=[
                ft.Text(self.titulo, size=24, weight=ft.FontWeight.BOLD),
                ft.Text(self.descripcion),
            ],
        )