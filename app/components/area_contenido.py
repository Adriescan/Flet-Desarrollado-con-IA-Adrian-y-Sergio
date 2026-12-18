"""Componente reutilizable: zona donde se muestra la pantalla activa."""

import flet as ft


class AreaContenido:
    """Contenedor cuyo contenido se sustituye al cambiar de sección."""

    def __init__(self):
        """Crea el contenedor vacío que ocupa todo el espacio disponible."""
        self._contenedor = ft.Container(expand=True, padding=20)

    def construir(self) -> ft.Container:
        """Devuelve el contenedor para colocarlo en el diseño de la página."""
        return self._contenedor

    def mostrar(self, control: ft.Control) -> None:
        """Cambia el contenido. Quien llame debe hacer page.update() después."""
        self._contenedor.content = control