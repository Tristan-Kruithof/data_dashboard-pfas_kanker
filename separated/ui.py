from shiny import ui

def app_ui(bill_rng):
    return ui.page_fluid(
        ui.input_slider(
            "total_bill", 
            "Bill amount", 
            min=bill_rng[0], 
            max=bill_rng[1], 
            value=bill_rng, 
            pre="$"
        ),
        ui.layout_columns(
            ui.value_box("Total tippers", ui.output_text("total_tippers")),
            ui.value_box("Average tip", ui.output_text("average_tip")),
            fill=False,
        )
    )

