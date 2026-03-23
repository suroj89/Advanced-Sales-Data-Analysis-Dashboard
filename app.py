from flask import Flask, render_template
from utils.analysis import *

app = Flask(__name__)


@app.route("/")

def dashboard():

    return render_template(

        "dashboard.html",

        total_sales=total_sales(),
        total_profit=total_profit(),

        region_labels=list(sales_by_region().keys()),
        region_values=list(sales_by_region().values()),

        category_labels=list(profit_by_category().keys()),
        category_values=list(profit_by_category().values()),

        month_labels=list(monthly_sales().keys()),
        month_values=list(monthly_sales().values()),

        product_labels=list(top_products().keys()),
        product_values=list(top_products().values())
    )


if __name__ == "__main__":
    app.run(debug=True)