from shiny import render, ui
from shiny.express import input

ui.panel_title("Hello Shiny!")
ui.input_slider("henk", "N", 20, 100, 50)


@render.text
def txt():
    return f"n*2 is {input.henk() * 2}"
