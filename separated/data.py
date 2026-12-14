import pandas as pd

def tips_data():
    return pd.DataFrame({
        "total_bill": [10, 20, 30, 40, 50],
        "tip": [1, 2, 3, 4, 5],
    })

def bill_range():
    df = tips_data()
    return df.total_bill.min(), df.total_bill.max()

