import pandas as pd
df = pd.read_csv("dataset/Europe Sales Records.csv")
# Remove duplicates
df.drop_duplicates(inplace=True)
# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])
print("Rows:", len(df))


dim_product = (
    df[["Item Type"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_product["Product_ID"] = range(1, len(dim_product)+1)
print(dim_product.head())


dim_country = (
    df[["Country", "Region"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_country["Country_ID"] = range(1, len(dim_country)+1)
print(dim_country.head())


dim_channel = (
    df[["Sales Channel"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_channel["Channel_ID"] = range(1, len(dim_channel)+1)
print(dim_channel.head())


dim_priority = (
    df[["Order Priority"]]
    .drop_duplicates()
    .reset_index(drop=True)
)
dim_priority["Priority_ID"] = range(1, len(dim_priority)+1)
print(dim_priority.head())


dim_date = pd.DataFrame()

dim_date["Date"] = pd.to_datetime(df["Order Date"].unique())

dim_date["Date_ID"] = range(1, len(dim_date)+1)

dim_date["Day"] = dim_date["Date"].dt.day
dim_date["Month"] = dim_date["Date"].dt.month
dim_date["Year"] = dim_date["Date"].dt.year
dim_date["Quarter"] = dim_date["Date"].dt.quarter
print(dim_date.head())





fact = df.copy()

fact = fact.merge(
    dim_product,
    on="Item Type"
)

fact = fact.merge(
    dim_country,
    on=["Country","Region"]
)

fact = fact.merge(
    dim_channel,
    on="Sales Channel"
)

fact = fact.merge(
    dim_priority,
    on="Order Priority"
)

fact = fact.merge(
    dim_date,
    left_on="Order Date",
    right_on="Date"
)


fact_sales = fact[[
    "Product_ID",
    "Country_ID",
    "Channel_ID",
    "Priority_ID",
    "Date_ID",
    "Units Sold",
    "Total Revenue",
    "Total Cost",
    "Total Profit"
]].copy()

fact_sales["Sales_ID"] = range(1, len(fact_sales)+1)


from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:postgres@localhost:5432/sales_dw"
)


dim_product.to_sql(
    "dim_product",
    engine,
    if_exists="replace",
    index=False
)

dim_country.to_sql(
    "dim_country",
    engine,
    if_exists="replace",
    index=False
)

dim_channel.to_sql(
    "dim_channel",
    engine,
    if_exists="replace",
    index=False
)

dim_priority.to_sql(
    "dim_priority",
    engine,
    if_exists="replace",
    index=False
)

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="replace",
    index=False
)

fact_sales.to_sql(
    "fact_sales",
    engine,
    if_exists="replace",
    index=False
)


dim_product.to_sql(
    "dim_product",
    engine,
    if_exists="replace",
    index=False
)

dim_country.to_sql(
    "dim_country",
    engine,
    if_exists="replace",
    index=False
)

dim_channel.to_sql(
    "dim_channel",
    engine,
    if_exists="replace",
    index=False
)

dim_priority.to_sql(
    "dim_priority",
    engine,
    if_exists="replace",
    index=False
)

dim_date.to_sql(
    "dim_date",
    engine,
    if_exists="replace",
    index=False
)

fact_sales.to_sql(
    "fact_sales",
    engine,
    if_exists="replace",
    index=False
)

