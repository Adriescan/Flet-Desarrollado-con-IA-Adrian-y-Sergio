"""Punto de entrada: configura la página y ensambla barra lateral y contenido."""

import flet as ft

from app.components.area_contenido import AreaContenido
from app.components.barra_lateral import BarraLateral, Seccion
from app.views.formulario_view import FormularioView
from app.views.listado_view import ListadoView

# Secciones del panel, en el orden en que aparecen en la barra.
SECCIONES = [
    Seccion(
        etiqueta="Digimons",
        icono=ft.Icons.LIST_ALT_OUTLINED,
        icono_activo=ft.Icons.LIST_ALT,
        crear_vista=ListadoView().construir,
    ),
    Seccion(
        etiqueta="Nuevo",
        icono=ft.Icons.ADD_CIRCLE_OUTLINE,
        icono_activo=ft.Icons.ADD_CIRCLE,
        crear_vista=FormularioView().construir,
    ),
]


def main(page: ft.Page):
    """Construye la página: barra lateral a la izquierda y contenido a la derecha."""
    page.title = "Panel de administración de Digimon"

    area = AreaContenido()
    # Pantalla inicial: la primera sección.
    area.mostrar(SECCIONES[0].crear_vista())

    def cambiar_seccion(indice: int):
        """Muestra la pantalla de la sección elegida y refresca la página."""
        area.mostrar(SECCIONES[indice].crear_vista())
        page.update()

    barra = BarraLateral(SECCIONES, cambiar_seccion)

    page.add(
        ft.SafeArea(
            expand=True,
            content=ft.Row(
                expand=True,
                controls=[
                    barra.construir(),
                    ft.VerticalDivider(width=1),
                    area.construir(),
                ],
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)