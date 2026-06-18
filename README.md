\# Insurance Claims Data Warehouse using SCD Type 2



\## Project Overview



This project demonstrates an end-to-end ETL pipeline built using Databricks, PySpark, and Delta Lake. The pipeline follows the Medallion Architecture (Bronze, Silver, Gold) and implements Slowly Changing Dimension (SCD) Type 2 to maintain historical customer records.



The project simulates an insurance company's customer, policy, and claims data processing workflow.



\---



\## Business Problem



Insurance customer information changes over time.



Examples:

\- Customer changes city

\- Customer changes marital status

\- Customer updates contact details



Business users need both:

1\. Current customer information

2\. Historical customer information



To solve this requirement, SCD Type 2 is implemented in the Gold layer.



\---



\## Architecture



Source Files

↓

Bronze Layer

↓

Silver Layer

↓

Gold Layer (SCD Type 2)

↓

Fact Tables

↓

Audit Logging

↓

Workflow Automation



\### Medallion Architecture



\#### Bronze Layer

\- Raw data ingestion

\- Stores source data without modifications

\- Adds ingestion timestamp



\#### Silver Layer

\- Data cleansing

\- Duplicate removal

\- Email validation

\- Standardization of data



\#### Gold Layer

\- Business-ready datasets

\- SCD Type 2 implementation

\- Historical tracking

\- Dimension modeling



\---



\## Technology Stack



\- Databricks

\- PySpark

\- Delta Lake

\- SQL

\- Data Warehousing

\- SCD Type 2

\- Medallion Architecture

\- Delta MERGE

\- ETL Pipelines



\---



\## Source Files



\### policyholders.csv



Contains customer information.



Columns:

\- policyholder\_id

\- name

\- city

\- phone

\- marital\_status

\- email



\### policies.csv



Contains insurance policy information.



Columns:

\- policy\_id

\- policyholder\_id

\- policy\_type

\- premium\_amount

\- status



\### claims.csv



Contains insurance claim information.



Columns:

\- claim\_id

\- policy\_id

\- claim\_amount

\- claim\_status

\- claim\_date



\---



\## Project Workflow



\### Step 1: Bronze Layer



Raw CSV files are loaded into Delta tables.



Output Table:



```text

bronze\_policyholders

```



Features:

\- Raw ingestion

\- Ingestion timestamp



\---



\### Step 2: Silver Layer



Data cleansing and validation.



Activities:

\- Standardize text fields

\- Remove duplicates

\- Validate email addresses

\- Store invalid records separately



Output Tables:



```text

silver\_policyholders

error\_policyholders

```



\---



\### Step 3: Gold Layer



SCD Type 2 implementation.



Output Table:



```text

dim\_policyholders

```



Additional Columns:



```text

start\_date

end\_date

is\_current

version

```



Example:



| policyholder\_id | city | is\_current | version |

|---------------|------|------------|----------|

|1001|HYDERABAD|N|1|

|1001|PUNE|Y|2|



Historical data is preserved.



\---



\### Step 4: Fact Layer



Claims transactions loaded into Fact table.



Output Table:



```text

fact\_claims

```



Stores:

\- Claim Amount

\- Claim Status

\- Claim Date



\---



\### Step 5: Audit Logging



Audit table tracks ETL execution.



Output Table:



```text

audit\_log

```



Tracks:

\- Table Name

\- Load Time

\- Record Count

\- Status



\---



\### Step 6: Data Quality Checks



Validation checks include:



\- Null Value Check

\- Duplicate Check

\- Record Count Validation



\---



\### Step 7: Workflow Automation



Databricks Workflow automates:



```text

Bronze

↓

Silver

↓

Gold

↓

Fact

```



Dependencies are configured between tasks.



\---



\## SCD Type 2 Logic



\### Change Detection



When customer attributes change:



Old Record:



| Customer | City | Current |

|-----------|------|----------|

| Rahul | Hyderabad | Y |



New Record:



| Customer | City | Current |

|-----------|------|----------|

| Rahul | Pune | Y |



Result:



| Customer | City | Current | Version |

|-----------|------|----------|----------|

| Rahul | Hyderabad | N | 1 |

| Rahul | Pune | Y | 2 |



Historical data is retained.



\---



\## Key Features



\- End-to-End ETL Pipeline

\- SCD Type 2 Historical Tracking

\- Delta Lake Storage

\- Incremental Data Processing

\- Audit Logging

\- Data Quality Validation

\- Fact and Dimension Modeling

\- Workflow Automation

\- Medallion Architecture



\---



\## Repository Structure



```text

insurance-claims-scd2-etl/

│

├── README.md

│

├── notebooks/

│   ├── 01\_Bronze\_Policyholders.py

│   ├── 02\_Silver\_Policyholders.py

│   ├── 03\_Gold\_SCD2.py

│   ├── 04\_Fact\_Claims.py

│   └── 05\_Data\_Quality\_Checks.py

│

├── sample\_data/

│   ├── policyholders.csv

│   ├── policies.csv

│   └── claims.csv

│

├── screenshots/

│   ├── bronze\_policyholders.png

│   ├── silver\_policyholders.png

│   ├── gold\_scd2\_history.png

│   ├── fact\_claims.png

│   ├── audit\_log.png

│   └── workflow\_success.png

│

└── architecture/

&#x20;   └── architecture.png

```



\---



\## Screenshots



Add screenshots for:



\- Bronze Layer Output

\- Silver Layer Output

\- Gold Layer SCD Type 2 Output

\- Fact Table Output

\- Audit Table Output

\- Workflow Success



\---



\## Resume Highlights



\- Built an enterprise ETL pipeline using Databricks, PySpark, and Delta Lake.

\- Implemented SCD Type 2 historical tracking for customer dimension management.

\- Designed and developed Bronze, Silver, and Gold layers using Medallion Architecture.

\- Built Fact and Dimension tables for analytical reporting.

\- Implemented audit logging and data quality validation framework.

\- Automated ETL workflows using Databricks Workflows.



\---



\## Future Enhancements



\- Auto Loader

\- Streaming ETL

\- Change Data Capture (CDC)

\- Apache Airflow Integration

\- Power BI Dashboard

\- CI/CD Pipeline



\---



\## Author



Sushanth Reddy



Data Engineering Project

Insurance Claims Data Warehouse using SCD Type 2

