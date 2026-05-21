import flet as ft

def main(page: ft.Page):
    def clicar(e):
        texto.value = "App Flet"
        page.update()
    
    def voltar(e):
        texto.value = "Usando Flet"
        page.update()    

    texto = ft.Text("Usando Flet")
    botao =ft.ElevatedButton("Clique aqui", on_click=clicar)
    botao_voltar = ft.ElevatedButton("Voltar", on_click=voltar)

    page.add(texto, botao, botao_voltar)

ft.app(target=main)