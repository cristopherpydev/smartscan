import flet as ft
from database import crud
def load_dashboard(page: ft.Page, CURSOR: object, CONN: object, usr_props: tuple):
    '''Builds up the dashboard View.'''
    
    fetch_op_products = crud.read_all_products()
    products, message = fetch_op_products

    page.controls.clear()

    page.title = "SmartScan - Products"
    page.bgcolor = ft.Colors.BLACK 
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.START

    username = usr_props[0] if usr_props else "Unknown"
    welcome_text = ft.Text(f"Welcome, {username}!", size=30, color=ft.Colors.WHITE)

    layout_constructioning = ft.DataTable(
            columns=[
                ft.DataColumn(ft.Text("Product name")),
                ft.DataColumn(ft.Text("Price"), numeric=True),
                ft.DataColumn(ft.Text("Stock"), numeric=True),
                ft.DataColumn(ft.Text("Image")),
                ft.DataColumn(ft.Text("QR Code")),
                ft.DataColumn(ft.Text("QR Code Value")),
            ],
            rows=[
                    ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(prod[1])),
                            ft.DataCell(ft.Text(prod[2])),
                            ft.DataCell(ft.Text(prod[3])),
                            ft.DataCell(ft.Text("Foo placeholder")),
                            ft.DataCell(ft.Text("Foo placeholder")),
                            ft.DataCell(ft.Text("Foo placeholder")),
                        ],)
                        for prod in products     
            ],
        ),

    page.add(layout_constructioning)
    page.update()

