# Databricks notebook source
for key in ("input_path", "state_path", "target_table"):
    dbutils.widgets.text(key, "")
source, state, target = [dbutils.widgets.get(k) for k in ("input_path", "state_path", "target_table")]
assert all((source, state, target))
stream = (spark.readStream.format("cloudFiles")
    .option("cloudFiles.format", "json")
    .option("cloudFiles.schemaLocation", state + "/schema")
    .load(source))
query = (stream.writeStream.format("delta")
    .option("checkpointLocation", state + "/checkpoint")
    .trigger(availableNow=True).toTable(target))
query.awaitTermination()
