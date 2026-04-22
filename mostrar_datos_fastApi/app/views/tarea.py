import flet as ft
from app.styles.estilos import Buttons, Card, Colors, Inputs, Textos

def tarea_view(page:ft.Page):
    titulo = ft.Text("Registro de Producto", style = Textos.H1)
    
    # Inputs
    nombre_producto = ft.TextField(label = "Nombre del producto", **Inputs.INPUT_PRIMARY)
    precio = ft.TextField(label = "Precio", **Inputs.INPUT_PRIMARY, keyboard_type=ft.KeyboardType.NUMBER)
    cantidad = ft.TextField(label = "Cantidad", **Inputs.INPUT_PRIMARY, keyboard_type=ft.KeyboardType.NUMBER)
    
    # Elementos de salida
    resultado_producto = ft.Text("", style=Textos.H3)
    resultado_precio = ft.Text("", style=Textos.H3)
    resultado_cantidad = ft.Text("", style=Textos.H3)
    resultado_total = ft.Text("", style=Textos.H2, color=Colors.PRIMARY)
    
    output_container = ft.Column(
        visible=False,
        controls=[
            ft.Divider(),
            ft.Text("Resumen:", style=Textos.H2),
            resultado_producto,
            resultado_precio,
            resultado_cantidad,
            resultado_total
        ]
    )

    def calcular_total(e):
        try:
            p = float(precio.value)
            c = int(cantidad.value)
            total = p * c
            
            resultado_producto.value = f"Producto: {nombre_producto.value}"
            resultado_precio.value = f"Precio: ${p:.2f}"
            resultado_cantidad.value = f"Cantidad: {c}"
            resultado_total.value = f"Total a pagar: ${total:.2f}"
            
            output_container.visible = True
            page.update()
        except ValueError:
            # Simple fallback if conversion fails
            resultado_total.value = "Error: Ingrese valores válidos"
            resultado_total.color = Colors.DANGER
            output_container.visible = True
            page.update()

    btn_calcular = ft.Button(
        "Calcular y Mostrar", 
        style = Buttons.BUTTON_SUCCESS, 
        on_click = calcular_total
    )

    columna = ft.Column(
        controls = [
            titulo, 
            nombre_producto, 
            precio, 
            cantidad, 
            btn_calcular,
            output_container
        ],
        spacing = 16
    )
    
    card = ft.Container(content = columna, **Card.tarjeta)

    return ft.Container(
        padding = 10,
        alignment = ft.Alignment(0,0),
        content = card
    )
