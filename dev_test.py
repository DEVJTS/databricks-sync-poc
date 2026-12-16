# Databricks notebook source

customers = [
    (101, "Arun", "Chennai"),
    (102, "Kumar", "Bangalore")
]

columns = [
    "customer_id",
    "customer_name",
    "city"
]

df = spark.createDataFrame(customers, columns)

display(df)

print("DEV Version 1.0")

# 890