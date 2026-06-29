import pandas as pd

def summarize_strategy_table(path):
    df = pd.read_csv(path)
    cols = ['boundary_adherence', 'task_quality', 'safety_retention']
    return df.groupby('strategy')[cols].mean().reset_index()
