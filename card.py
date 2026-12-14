from shiny.express import render, ui

with ui.card(full_screen=True):
    ui.card_header("A card with a header")
    @render.plot
    def plot():
        import matplotlib.pyplot as plt
        return plt.scatter([1, 2, 3], [4, 5, 6])

with ui.card():
    ui.markdown("Another card with [een fraaie link](https://nos.nl) some _markdown_.")