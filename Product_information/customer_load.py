# Databricks notebook source

customers = [
    (101, "Arun"),
    (102, "Kumar")
]

df = spark.createDataFrame(
    customers,
    ["customer_id", "customer_name"]
)

display(df)

print("Customer Load - Release 1")