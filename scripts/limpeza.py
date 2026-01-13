import pandas as pd

def tratar_nulos(df: pd.DataFrame) -> pd.DataFrame:
    return df.fillna(0)
