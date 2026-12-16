# Databricks notebook source
from pyspark.sql import functions as F
for key in ("input_path", "bronze_table", "gold_table"):
    dbutils.widgets.text(key, "")
source, bronze, gold = [dbutils.widgets.get(k) for k in ("input_path", "bronze_table", "gold_table")]
assert all((source, bronze, gold))
orders = spark.read.json(source)
orders.write.format("delta").mode("overwrite").saveAsTable(bronze)
lines = orders.select("order_id", "order_status", F.explode("items").alias("item"))
summary = (lines.filter(F.col("order_status") == "Completed")
    .groupBy(F.col("item.category").alias("category"))
    .agg(F.sum(F.col("item.price") * F.col("item.quantity")).alias("revenue")))
summary.write.format("delta").mode("overwrite").saveAsTable(gold)
