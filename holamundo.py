import flet as ft

def main(page: ft.Page):
    page.title = "Hola Mundo"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    page.add(ft.Text("Hola Mundo", size=50))

ft.run(main)