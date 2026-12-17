import pandas as pd
import plotly.express as px
from shiny import render, ui
from shinywidgets import render_plotly

df = pd.read_csv("../data/pdh_export.csv")

# Bepaal het gemiddelde van de pfas_sum per stad
pfas_sum_city_mean = df.groupby('city')['pfas_sum'].mean().sort_values(ascending=True)
pfas_city = pfas_sum_city_mean.index
pfas_sum = pfas_sum_city_mean.values
@render_plotly
def bar_plot_city_mean():
    fig = px.bar(
    pfas_sum_city_mean,
        x = pfas_city,
        y = pfas_sum,
        title = "Interactive pfas plot",
        color_discrete_sequence = ["crimson"]
    )

    unique_cities = df['city'].nunique()
    # 0.5 is voor padding anders zijn sommige bars van de plot niet geheel te zien
    # Of hebben ze rare gaten aan de zijkanten.
    fig.update_xaxes(range=[unique_cities - 15 - 0.5, unique_cities - 0.5])
    fig.show()


#def tips_data():
#    return pd.DataFrame({
#        "total_bill": [10, 20, 30, 40, 50],
#       "tip": [1, 2, 3, 4, 5],
#    })

#def bill_range():
#    df = tips_data()
#    return df.total_bill.min(), df.total_bill.max()

