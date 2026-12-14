from shiny import render

def logic(input, output, session, tips_data):
    
    @output
    @render.text
    def total_tippers():
        df = tips_data()
        min_val, max_val = input.total_bill()  
        df = df[(df.total_bill >= min_val) & (df.total_bill <= max_val)]
        return str(df.shape[0])
    
    @output
    @render.text
    def average_tip():
        df = tips_data()
        min_val, max_val = input.total_bill()
        df = df[(df.total_bill >= min_val) & (df.total_bill <= max_val)]
        if df.shape[0] > 0:
            perc = df.tip / df.total_bill
            return f"{perc.mean():.1%}"
        return "0%"

