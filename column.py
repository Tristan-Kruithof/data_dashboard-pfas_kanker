from shiny.express import ui, render

with ui.layout_columns(col_widths=[3,9]):
    with ui.card():
        "Card 1"
    with ui.card():
        "Card 2"
    with ui.card():
        "Card 3"

    with ui.card():
        @render.ui
        def _():
            p = 'bart'
            return f'Hallo {p}'

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"

    with ui.card():
        "Dingen"