from utils.data_loader import load_data


def total_sales():

    df = load_data()

    return int(df["sales"].sum())


def total_profit():

    df = load_data()

    return int(df["profit"].sum())


def sales_by_region():

    df = load_data()

    result = df.groupby("region")["sales"].sum()

    return result.to_dict()


def profit_by_category():

    df = load_data()

    result = df.groupby("category")["profit"].sum()

    return result.to_dict()


def monthly_sales():

    df = load_data()

    df["month"] = df["date"].dt.month

    result = df.groupby("month")["sales"].sum()

    return result.to_dict()


def top_products():

    df = load_data()

    result = df.groupby("product")["sales"].sum().sort_values(ascending=False)

    return result.to_dict()