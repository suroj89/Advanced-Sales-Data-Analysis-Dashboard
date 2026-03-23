import pandas as pd
import os

def load_data():

    base_dir = os.path.dirname(os.path.dirname(__file__))

    file_path = os.path.join(base_dir, "dataset", "employee_data.csv")

    df = pd.read_csv(file_path)

    # remove spaces
    df.columns = df.columns.str.strip()

    # convert date column
    df["date"] = pd.to_datetime(df["date"])

    return df