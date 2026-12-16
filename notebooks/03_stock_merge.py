# Databricks notebook source
from delta.tables import DeltaTable
from pyspark.sql import functions as F
for key in ("input_path", "target_table"):
    dbutils.widgets.text(key, "")
source, target = [dbutils.widgets.get(k) for k in ("input_path", "target_table")]
assert source and target
updates = spark.read.json(source).withColumn("trading_date", F.to_date("trading_date"))
keys = ["stock_id", "trading_date"]
assert not updates.filter("stock_id IS NULL OR trading_date IS NULL").take(1)
assert not updates.groupBy(*keys).count().filter("count > 1").take(1)
if not spark.catalog.tableExists(target):
    updates.write.format("delta").saveAsTable(target)
else:
    (DeltaTable.forName(spark, target).alias("t").merge(updates.alias("s"),
        "t.stock_id = s.stock_id AND t.trading_date = s.trading_date")
        .whenMatchedUpdateAll().whenNotMatchedInsertAll().execute())
DeltaTable.forName(spark, target).history().show()
