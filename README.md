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

I also explored JDBC ingestion, binary files, SQL warehouses, Delta Sharing, Lakehouse Federation, row filters, column masks and governed tags during course exercises. These topics are covered in the course notebook exports rather than the four standalone examples.

## GizmoBox architecture

I explored a retail data model with customers, addresses, orders, memberships, payments and refunds.

![GizmoBox data model](screenshots/gizmobox-data-model.png)

The course architecture uses ADLS and Azure SQL as sources for Bronze, Silver and Gold tables.

![Medallion architecture](screenshots/medallion-architecture.png)

## Repository contents

- `exports/`: two native Databricks course notebook exports (123 and 69 notebook entries, with overlap).
- `data/course/`: GizmoBox, CircuitBox, stock prices and technology company datasets.
- `data/customers/`, `data/orders/`, `data/stocks/`: small independent practice fixtures.
- `notebooks/`: four standalone practice implementations.
- `docs/`: setup and import instructions.

## Data and course credit

My practice follows Udemy Databricks data engineering training. The native exports, course datasets and architecture diagrams are course materials, not independently authored implementations. The exact course title, instructor and redistribution license are unconfirmed. Obtain permission before publicly distributing those materials. The four standalone examples use independent fixtures.
