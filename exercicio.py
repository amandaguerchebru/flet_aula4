import flet as ft

def main(page: ft.Page):
    def mostrar_mensagem(e):
        page.add(ft.Text("Venha fazer parte do meu grupo de amigos! (Come being part of my friends group!😁💕)", size=20))

    page.add(
        ft.Text(
            "Olá, eu sou a Kitty! Eu sou uma gata. (Hello, I´m Kitty! I am a cat. 😽)",
            size=24,
            weight=ft.FontWeight.W_800
        ),
        ft.Image(
            src="images/hellokitty.webp",
            height=200
            ),
        ft.Button(
            content="Clique aqui",
            on_click=mostrar_mensagem,
            bgcolor="red"
        )
    )

ft.app(main)