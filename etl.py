from pathlib import Path
import pandas as pd

print("Exctracting data...")
def extract():
    file = Path(r"C:\Users\IVY\Documents\employees.csv")

    return pd.read_csv(file)

print("Transforming data...")
def transform(df):

    df = df.interpolate(method="linear")
    return df
print("Loading data...")
def load(df):

    df.to_csv(r"C:\Users\IVY\Documents\cleaned_employees.csv")

print("ETL Succesfully Completed.")
    


df = extract()
df = transform(df)
load(df)