import flet as ft

def foo(page:ft.Page):
    '''foo code just for understanding and building'''
    #=== BUTTONS=== #
    page.add(ft.ElevatedButton("The button"))
    #for final actions like save or confirm

    page.add(ft.FilledButton("The button"))
    #for util separation between fore and background

    page.add(ft.FloatingActionButton("The button"))
    #material design for floation action button