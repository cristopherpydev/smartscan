import flet as ft
from database import database_init
from database import crud
from scripts.dashboard import load_dashboard
CONN, CURSOR = database_init.connect_or_create_db()

def main(page:ft.Page):
    # ==== page config ==== #
    page.title = "smartscan"
    page.window.width = 1200
    page.window.height = 800
    page.bgcolor = ft.Colors.DEEP_ORANGE_300
    
    def _on_login_button_click(e):
        username_val = username.value
        password_val = password.value
        response = crud.read_user_login_data(username_val, password_val, CURSOR)
        match response[0]:
            case 'found':
                load_dashboard(page, CURSOR, CONN, response[1])
            case 'not found':
                page.snack_bar = ft.SnackBar(ft.Text("The username was not found.", color=ft.Colors.WHITE))
                page.snack_bar.open = True
                page.update()
            case 'wrong password':
                page.snack_bar = ft.SnackBar(ft.Text("A password was not found for that account.", color=ft.Colors.WHITE))
                page.snack_bar.open = True
                page.update()



    username = ft.TextField(label="Username", max_length=20, color=ft.Colors.BLACK, label_style=ft.TextStyle(color=ft.Colors.BLACK), border_color=ft.Colors.BLACK, focused_border_color=ft.Colors.BLACK, cursor_color=ft.Colors.BLACK)
    password = ft.TextField(label="Password", can_reveal_password=True, password=True, max_length=26, color=ft.Colors.BLACK, label_style=ft.TextStyle(color=ft.Colors.BLACK), border_color=ft.Colors.BLACK, focused_border_color=ft.Colors.BLACK, cursor_color=ft.Colors.BLACK)
    login_btn = ft.FilledButton("Login", on_click=_on_login_button_click)
    text = ft.Text("Login", size=28)
    main_layout = ft.Container(
        ft.Column(
            [
                username,
                password,
                login_btn
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15,
        ),
        alignment=ft.Alignment.CENTER,
        width=350, 
        border_radius=10,
        bgcolor=ft.Colors.WHITE,
        padding=20,
    )
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    
    page.add(text, main_layout)


def start_app():
    ft.app(target=main)

