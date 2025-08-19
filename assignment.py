import sqlite3
import pandas as pd

conn = sqlite3.connect("database.db")

customers = pd.read_sql("SELECT customer_id, age FROM customers;", conn)
sales     = pd.read_sql("SELECT sales_id, customer_id FROM sales;", conn)
orders    = pd.read_sql("SELECT sales_id, item_id, quantity FROM orders;", conn)
items     = pd.read_sql("SELECT item_id, item_name FROM items;", conn)

# print(items)

#customer between 18–35
cust_df = customers.loc[customers["age"].between(18, 35), ["customer_id","age"]]
# print(cust_df)

#joining sales and cutomer df
sale_cust_df = sales.merge(cust_df, on="customer_id", how="inner")
# print(sale_cust_df)

#joining orders and sales_cust_df
ord_df = orders.merge(sale_cust_df[["sales_id", "customer_id", "age"]], on="sales_id", how="inner")
# print(ord_df)

# joining ord_df and items
orders_full_df = ord_df.merge(items, on="item_id", how="inner")
print(orders_full_df)

# performing aggregation quantity per customer
result_df = orders_full_df.groupby(["customer_id", "age","item_name"], as_index=False)["quantity"].sum()

# Items with no purchase (total quantity=0) should be omitted
result_df = result_df[result_df["quantity"] > 0]
result_df["quantity"] = result_df["quantity"].astype("int64")

#saving final df as csv with ';' as delimiter
result_df.to_csv("result.csv", sep=";", index=False)

print(result_df)
