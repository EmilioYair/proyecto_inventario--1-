import flet as ft
class Colors:
    BG = "#E2E2E2"
    CARD = "#090FBD"
    BORDER = "#090FBD"
    TEXT = "#656464"
    PRIMARY = "#5941C4"
    SUCCESS = "#31C25F"
    INFO = "#5798CA"
    DANGER = "#FF0000"
    WHITE = "#FFFFFF"
    BLACK = "#000000"

class Textos_estilos:
    H1 = ft.TextStyle(size = 26, height = 1.2, weight = ft.FontWeight.W_300, font_family = "sans_serif", color = Colors.TEXT)
    H2 = ft.TextStyle(size = 20, height = 1.2, weight = ft.FontWeight.W_300, font_family = "sans_serif", color = Colors.TEXT)
    H3 = ft.TextStyle(size = 14, height = 1.2, weight = ft.FontWeight.W_300, font_family = "sans_serif", color = Colors.TEXT)
    H4 = ft.TextStyle(size = 13, height = 1.2, weight = ft.FontWeight.W_400, font_family = "sans_serif", color = Colors.TEXT)
    text = ft.TextStyle(size = 12, height = 1.2, weight = ft.FontWeight.W_300, font_family = "sans_serif", color = Colors.TEXT)

class Inputs:
    INPUT_PRIMARY = {
        "border_color": Colors.BORDER,
        "focused_border_color": Colors.PRIMARY,
        "cursor_color": Colors.PRIMARY,
        "width": 500,
        "text_style": Textos_estilos.text,
        "label_style": Textos_estilos.text,
        "bgcolor": Colors.BG
    }

class Buttons:
    BUTTON_PRIMARY = ft.ButtonStyle(bgcolor = Colors.PRIMARY, color = Colors.WHITE, padding = 10, shape = ft.RoundedRectangleBorder(radius = 8))
    BUTTON_SUCCESS = ft.ButtonStyle(bgcolor = Colors.SUCCESS, color = Colors.WHITE, padding = 10, shape = ft.RoundedRectangleBorder(radius = 8))
    BUTTON_DANGER = ft.ButtonStyle(bgcolor = Colors.DANGER, color = Colors.WHITE, padding = 10, shape = ft.RoundedRectangleBorder(radius = 8))

class Card:
    tarjeta = {
        "width": 600,
        "padding": 16,
        "border_radius": 12,
        "bgcolor": Colors.BG,
        "border": ft.Border.all(2, Colors.BORDER)
    }
