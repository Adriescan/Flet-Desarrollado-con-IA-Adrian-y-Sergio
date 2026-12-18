"""Pantalla del formulario de alta y edición de Digimons."""

import flet as ft

from app.components.encabezado_seccion import EncabezadoSeccion


class FormularioView:
    """Pantalla de formulario (de momento solo el esqueleto)."""

    def construir(self) -> ft.Control:
        """Devuelve el control con el contenido de la pantalla."""
        return EncabezadoSeccion(
            "Nuevo Digimon",
            "Aquí irá el formulario de alta y edición.",
        ).construir()