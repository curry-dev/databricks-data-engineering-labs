# Setup

1. Create a development catalog and schema in a Unity Catalog enabled workspace.
2. Create a volume for input files and a separate writable volume for streaming state. Upload the sample JSON files to separate folders by entity.
3. Import the Python notebooks as Databricks source notebooks. Set their widgets to the corresponding volume paths and fully qualified table names. Use distinct tables for batch and streaming experiments.
4. Run the batch notebook and the streaming notebook independently. For the stock notebook, upload the stock fixture and run twice to explore repeatable upserts.
5. Configure a Lakeflow Spark Declarative Pipelines pipeline for the SQL example; replace the source table placeholder with your Bronze orders table. Choose a development target schema.

## Governance and jobs

Use an Azure Databricks access connector and storage credential for external locations. Grant the job identity only the required catalog, schema, volume and table permissions. Keep checkpoint directories unique per stream. Schedule ingestion before downstream transformations, and stop publication on failed validation. Federation, sharing and governed tags require separate workspace configuration and are not enabled by these examples.

## Native course notebooks

In a Databricks workspace, use Import to upload either DBC file from `exports/` into a separate folder. The exports overlap, so keep them separate. Upload the appropriate files from `data/course/` to the landing storage expected by the notebooks. Review catalog names, storage paths, JDBC endpoints and permissions before running. Configure database credentials through a secret scope rather than entering passwords in notebook source. The JDBC and federation examples require environment-specific configuration. The course exports have not been validated in a live workspace.
