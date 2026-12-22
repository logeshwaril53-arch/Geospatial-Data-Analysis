import pandas as pd
import plotly.express as px

sales = pd.read_csv("store_sales_india.csv")
coords = pd.read_csv("city_coordinates.csv")
sales["order_date"] = pd.to_datetime(sales["order_date"])

state = sales.groupby("state").agg(
    total_sales_inr=("sales_inr", "sum"),
    total_profit_inr=("profit_inr", "sum"),
    unique_orders=("order_id", "nunique"),
    unique_customers=("customer_id", "nunique")
).reset_index()
state["sales_per_customer_inr"] = state["total_sales_inr"] / state["unique_customers"]
year = sales.pivot_table(index="state", columns=sales.order_date.dt.year,
                         values="sales_inr", aggfunc="sum", fill_value=0).reset_index()
year.columns = ["state"] + [str(x) for x in year.columns[1:]]
state = state.merge(year, on="state")
state["sales_growth_pct"] = (state["2025"] - state["2024"]) / state["2024"] * 100
state.to_csv("Task4_Statewise_Analysis.csv", index=False)

city = sales.groupby("city", as_index=False).agg(sales_inr=("sales_inr", "sum"))
city = city.merge(coords[["city", "latitude", "longitude"]], on="city")
fig = px.scatter_geo(city, lat="latitude", lon="longitude", size="sales_inr",
                     color="sales_inr", hover_name="city", scope="asia",
                     title="India Sales by City | 2024–2025",
                     color_continuous_scale="Viridis")
fig.update_geos(fitbounds="locations")
fig.show()
