"""Pantalla del listado de Digimons."""

import flet as ft

from app.components.encabezado_seccion import EncabezadoSeccion


class ListadoView:
    """Pantalla de listado (de momento solo el esqueleto)."""

    def construir(self) -> ft.Control:
        """Devuelve el control con el contenido de la pantalla."""
        return EncabezadoSeccion(
            "Listado de Digimons",
            "Aquí irá la tabla con la búsqueda.",
        ).construir()