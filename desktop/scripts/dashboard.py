# dashboard.py
import flet as ft

def load_dashboard(page: ft.Page, CURSOR: object, CONN: object, usr_props: tuple):
    '''Builds up the dashboard View.'''
    
    page.controls.clear()

    page.title = "SmartScan - Dashboard"
    page.bgcolor = ft.Colors.BLUE_GREY_800 
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.START

    username = usr_props[0] if usr_props else "Unknown"
    welcome_text = ft.Text(f"Welcome, {username}!", size=30, color=ft.Colors.WHITE)

    page.add(welcome_text)
    page.update()