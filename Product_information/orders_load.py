# Databricks notebook source

orders = [
    (1001, 101),
    (1002, 102)
]

df = spark.createDataFrame(
    orders,
    ["order_id", "customer_id"]
)

display(df)

print("Orders Load - Release 1")