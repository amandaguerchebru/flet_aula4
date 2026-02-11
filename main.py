import flet as ft 

def main(page: ft.Page):
    page.title = "Meu App"
    #CLASSES = PLANTA DA CASA - INSTÂNCIA DA CLASSE = CONSTRUÇÃO DA CASA
    # Page = um objeto/casa pronta - ft.Page = classe/planta da casa
    page.add(
        ft.Text(
            "Bem-vindo ao meu App!", 
            size=24,
            # Aumentar a EXPESSURA do texto
            weight=ft.FontWeight.W_600,
            color="red"
        ),
        ft.Text("Eu me chamo Amanda."),
        ft.Button(
            content="Botão ativado"
        ),
        ft.Button(
            content="Botão desativado",
            disabled=True
        ),
        ft.Button(
            content="Botão colorido",
            bgcolor="blue",
            color="white"
        ),
        ft.Image(
            src="https://www.sp.senai.br/images/senai.svg",
            width=150,
            height=150
        )
    )
ft.app(main)