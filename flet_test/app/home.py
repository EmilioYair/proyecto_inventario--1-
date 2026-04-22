# app/home.py
import flet as ft

def main(page: ft.Page):
    page.title = "Sistema de Inventario"
    page.add(ft.Text("Bienvenido al Sistema de Inventario"))

if __name__ == "__main__":
    ft.app(target=main)
