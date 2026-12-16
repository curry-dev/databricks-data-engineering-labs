# Databricks Data Engineering Labs

![Databricks](https://img.shields.io/badge/Databricks-FF3621?logo=databricks&logoColor=white) ![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![Delta Lake](https://img.shields.io/badge/Delta_Lake-003366) ![SQL](https://img.shields.io/badge/SQL-475569)

I use this repository to practice how Databricks handles batch and streaming data, from file ingestion to analytical tables. The examples focus on retail orders, customer changes and stock prices. These are standalone practice implementations inspired by Databricks course exercises, not a production deployment.

```mermaid
flowchart LR
 A[Source files] --> B[Auto Loader / batch]
 B --> C[Bronze Delta]
 C --> D[Silver transformations]
 D --> E[Gold order summary]
 F[Unity Catalog] -. governance .-> C
 F -. governance .-> E
```

## Labs

| Lab | What I practice |
|---|---|
| Batch orders | Nested JSON, explode, revenue aggregation |
| Streaming customers | Auto Loader, checkpoints, schema tracking |
| Stock prices | Delta MERGE and time travel |
| Lakeflow | Declarative tables and quality expectations |
| Governance | Access controls and orchestration design |

## Running the labs

See [setup](docs/setup.md). The notebooks are independent examples; run them in a disposable development catalog. They have not been validated on a live workspace.

## Learning scope

I also explored JDBC ingestion, binary files, SQL warehouses, Delta Sharing, Lakehouse Federation, row filters, column masks and governed tags during course exercises. These topics are not implemented in the standalone notebooks here.

## Data and course credit

The exercises were inspired by Udemy Databricks data engineering training. Course title and instructor are not confirmed. Original course notebooks are not redistributed. The included tiny fixtures are independently written examples; the original course datasets can be used locally if permitted by their terms.
