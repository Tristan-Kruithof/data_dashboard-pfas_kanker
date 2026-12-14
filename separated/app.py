from shiny import App

from ui import app_ui
from logic import logic
from data import tips_data, bill_range

app = App(app_ui(bill_range()), lambda input, output, session: logic(input, output, session, tips_data))

