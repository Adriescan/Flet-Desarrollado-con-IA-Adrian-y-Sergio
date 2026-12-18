"""Componente reutilizable: barra lateral de navegación."""

from collections.abc import Callable
from dataclasses import dataclass

import flet as ft


@dataclass
class Seccion:
    """Describe una sección del panel: su aspecto en la barra y su pantalla."""

    etiqueta: str
    icono: ft.Icons
    icono_activo: ft.Icons
    # Función sin argumentos que devuelve el control de la pantalla.
    crear_vista: Callable[[], ft.Control]


class BarraLateral:
    """Barra lateral que avisa de qué sección se ha seleccionado."""

    def __init__(self, secciones: list[Seccion], al_cambiar: Callable[[int], None]):
        """Guarda las secciones y la función a llamar al cambiar de pestaña."""
        self.secciones = secciones
        self.al_cambiar = al_cambiar

    def construir(self) -> ft.NavigationRail:
        """Devuelve el control NavigationRail con un destino por sección."""
        return ft.NavigationRail(
            selected_index=0,
            label_type=ft.NavigationRailLabelType.ALL,
            min_width=100,
            group_alignment=-0.9,
            on_change=self._manejar_cambio,
            destinations=[
                ft.NavigationRailDestination(
                    icon=seccion.icono,
                    selected_icon=seccion.icono_activo,
                    label=seccion.etiqueta,
                )
                for seccion in self.secciones
            ],
        )

    def _manejar_cambio(self, e):
        """Traduce el evento de Flet en el índice de la sección elegida."""
        indice = e.control.selected_index
        if indice is not None:
            self.al_cambiar(indice)