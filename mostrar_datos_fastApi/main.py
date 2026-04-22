import flet as ft
from app.views.mostrar_productos import products_view

def main(page:ft.Page):
    page.title = "Sistema de Inventario - FastAPI"
    page.scroll = ft.ScrollMode.ADAPTIVE
    page.bgcolor = "#F0F0F0" 
    page.add(products_view(page))

if __name__ == "__main__":
    ft.run(main)
