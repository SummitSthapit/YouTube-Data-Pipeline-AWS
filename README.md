#  YouTube Data Pipeline on AWS

An end-to-end AWS Data Engineering project that ingests, transforms, catalogs, and analyzes YouTube Trending data using a modern cloud-based data lake architecture.

The project demonstrates how raw data can be processed through multiple stages using AWS services such as **Amazon S3, AWS Lambda, AWS Glue, Amazon Athena, Amazon EventBridge, and Amazon SNS**, following a Medallion (Bronze → Silver → Gold) architecture.

---

##  Project Overview

The objective of this project is to build a scalable and automated data pipeline capable of processing YouTube Trending datasets from multiple countries.

The pipeline automatically:

* Stores raw CSV and JSON files in Amazon S3
* Converts JSON category files into tabular format
* Cleans and transforms raw datasets(CSV) into Parquet format
* Catalogs datasets using AWS Glue Crawlers
* Queries data using Amazon Athena
* Sends notifications on successful ETL completion or on any error through Amazon SNS
* Organizes data into Bronze, Silver, and Gold layers for analytics

---

#  Architecture

```text
                         Amazon EventBridge
                     (Scheduled Trigger)
                               │
                               ▼
                    AWS Step Functions
                 (Pipeline Orchestration)
                               │
               ┌───────────────┴────────────────┐
               │                                │
               ▼                                ▼
      YouTube Data API                  Kaggle Dataset
               │                                │
               ▼                                ▼
 AWS Lambda (Data Ingestion)      boto3 / Bash Upload Script
               │                                │
               └───────────────┬────────────────┘
                               ▼
                     Amazon S3 (Bronze Layer)
                               │
                ┌──────────────┴──────────────┐
                │                             │
                ▼                             ▼
      AWS Glue Crawler          AWS Lambda (JSON → Parquet)
                │                             │
                ▼                             ▼
        Bronze Glue Catalog        Category Parquet Files
                │                             │
                └──────────────┬──────────────┘
                               ▼
                   AWS Glue ETL Job
                  Bronze → Silver
                               │
                               ▼
                    Amazon S3 (Silver Layer)
                               │
                               ▼
                     AWS Glue Crawler
                               │
                               ▼
                     Silver Glue Catalog
                               │
                               ▼
                AWS Lambda (Data Quality)
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
           Quality Failed              Quality Passed
                 │                           │
                 ▼                           ▼
      Amazon SNS Notification      AWS Glue ETL Job
                                   Silver → Gold
                                           │
                                           ▼
                                   Amazon S3 (Gold Layer)
                                           │
                                           ▼
                                    AWS Glue Crawler
                                           │
                                           ▼
                                     Gold Glue Catalog
                                           │
                                           ▼
                                Amazon SNS Notification
                                           │
                                           ▼
                                    Amazon Athena
                           (Bronze / Silver / Gold)
```

---

# AWS Services Used

| Service | Purpose |
|----------|---------|
| Amazon EventBridge | Triggers the pipeline on a scheduled interval |
| AWS Step Functions | Orchestrates the complete ETL workflow |
| AWS Lambda | YouTube API ingestion, JSON-to-Parquet conversion, and data quality validation |
| Amazon S3 | Stores Bronze, Silver, and Gold datasets |
| AWS Glue ETL | Transforms and aggregates data using PySpark |
| AWS Glue Crawlers | Automatically discovers schemas and creates Glue Catalog tables |
| AWS Glue Data Catalog | Central metadata repository for Athena |
| Amazon Athena | Serverless SQL queries on all data lake layers |
| Amazon SNS | Sends success and failure notifications |
| IAM | Access control and service permissions |
---

#  Project Structure

```
YouTube-Data-Pipeline-AWS
│
├── Data/
│   └── Sample datasets / testing data
│
├── glue_jobs/
│   ├── bronze_to_silver.py
│   └── silver_to_gold.py
│
├── iam/
│   ├── yt-data-glue.json
│   ├── yt-data-lambda.json
│   └── yt-data-stepfunc.json
│
├── lambda/
│   ├── data_quality/
│   │   └── lambda_function.py
│   ├── json_to_parquet/
│   │   └── lambda_function.py
│   └── yt_data_api_ingestion/
│       └── lambda_function.py
│
├── scripts/
│   ├── aws_copy.py
│   ├── aws_copy.sh
│   └── info.md
│
├── step_functions/
│   └── pipeline.py
│
├── requirements.txt
└── README.md
```

---

---

#  Data Pipeline Flow

## Data Sources

The pipeline ingests data from two independent sources:

- **YouTube Data API**, which provides the latest trending video statistics.
- **Kaggle YouTube Trending Dataset**, which provides historical trending data.

Historical datasets are uploaded to Amazon S3 using **boto3** or a Bash upload script, while live data is collected through an AWS Lambda function.

---

## Bronze Layer

Both ingestion sources store their raw datasets in the Bronze layer of Amazon S3.

A Glue Crawler scans the Bronze bucket and creates the first Glue Catalog, allowing the raw data to be queried directly using Amazon Athena.

---

## Parallel Data Transformation

AWS Step Functions executes two transformation tasks in parallel:

- A Lambda function converts the category JSON reference data into Parquet format.
- An AWS Glue ETL job cleans, transforms, and converts the raw CSV datasets into Parquet format.

Both outputs are stored in the Silver layer of Amazon S3.

---

## Silver Layer

A Glue Crawler scans the Silver bucket and updates the Glue Catalog, making the cleaned datasets available for SQL analysis through Amazon Athena.

---

## Data Quality Validation

A dedicated Lambda function validates the transformed datasets by performing data quality checks.

If the validation fails, the pipeline stops and an Amazon SNS notification is sent.

If the validation succeeds, the workflow continues to the final transformation stage.

---

## Gold Layer

The Silver-to-Gold AWS Glue ETL job performs analytical aggregations to generate curated datasets, including:

- Trending Video Analytics
- Category Analytics
- Channel Analytics

The results are stored in the Gold layer of Amazon S3.

A final Glue Crawler updates the Gold Glue Catalog, enabling optimized SQL queries through Amazon Athena.

---

## Analytics

Amazon Athena can query datasets directly from all three layers:

- Bronze (Raw Data)
- Silver (Cleaned Data)
- Gold (Business Analytics)

without requiring any additional infrastructure.

---

## Notifications

Amazon SNS provides automated notifications for:

- Pipeline completion
- Data quality failures
- Transformation failures
- Ingestion failures

allowing pipeline executions to be monitored without manually checking AWS services.

---

#  Technologies Used

* Python
* PySpark
* SQL
* AWS Lambda
* Amazon S3
* AWS Glue
* Amazon Athena
* Amazon EventBridge
* Amazon SNS
* IAM

---

#  Features

- Scheduled execution using Amazon EventBridge
- Workflow orchestration with AWS Step Functions
- Hybrid ingestion from YouTube Data API and Kaggle datasets
- Bronze → Silver → Gold data lake architecture
- Parallel data transformation
- Automated schema discovery with AWS Glue Crawlers
- Data quality validation before Gold layer processing
- Serverless SQL analytics using Amazon Athena
- Automated success and failure notifications through Amazon SNS
- Fully serverless and scalable AWS data engineering pipeline

---


#  Dataset

This project uses the **YouTube Trending Videos Dataset** ,https://www.kaggle.com/datasets/datasnaek/youtube-new, containing trending video statistics across multiple countries.

The dataset includes:

* Video Title
* Channel Title
* Category ID
* Publish Time
* Views
* Likes
* Comments
* Region
* Trending Date

---

#  Future Improvements

* Apache Airflow orchestration
* Apache Kafka streaming ingestion
* AWS Redshift warehouse
* CI/CD using GitHub Actions
* Interactive dashboards with Amazon QuickSight or Power BI

---


