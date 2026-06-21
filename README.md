# ERP Data Migration Pipeline

## Project Overview

An end-to-end ERP data migration pipeline built using Python, FastAPI, and Pandas.

The project simulates a real-world accounting system migration workflow where data is extracted from a source ERP system, stored in a raw layer, cleaned and transformed, validated, and converted into a destination-ready format for systems such as QuickBooks.

The pipeline follows a **Bronze → Silver → Gold data architecture** commonly used in modern data engineering platforms.

---

## Architecture

```
Source ERP API (FastAPI)
          |
          |
          ▼
   Data Ingestion Layer
          |
          |
          ▼
   Bronze Layer
   (Raw JSON Data)
          |
          |
          ▼
   Silver Layer
   (Cleaned & Standardized Data)
          |
          |
          ▼
   Validation Layer
   (Data Quality Checks)
          |
          |
          ▼
   Gold Layer
   (Destination ERP Schema)
          |
          |
          ▼
 QuickBooks Ready Data
```

---

## Key Features

* REST API based data extraction
* Automated ETL pipeline
* Bronze-Silver-Gold data architecture
* Data cleaning and standardization
* Schema mapping for destination systems
* Data validation checks
* Pipeline orchestration using Python CLI
* Logging support
* Parquet-based data storage

---

## Tech Stack

### Programming Language

* Python

### Backend API

* FastAPI

### Data Processing

* Pandas
* PyArrow
* Parquet

### API Communication

* REST APIs
* JSON

### Development Tools

* Git
* GitHub
* Python Virtual Environment

---

## Project Workflow

### 1. Data Extraction

The ingestion layer extracts data from the source ERP API.

Supported entities:

* Customers
* Vendors
* Invoices
* Ledger Entries

Example:

```
GET /customers
GET /vendors
GET /invoices
GET /ledger
```

Raw responses are stored without modification.

---

### 2. Bronze Layer

The Bronze layer stores raw source data.

Purpose:

* Preserve original data
* Maintain migration history
* Enable reprocessing if required

Example:

```
bronze/

├── customers/
├── vendors/
├── invoices/
└── ledger/
```

---

### 3. Silver Layer

The Silver layer performs data cleaning and transformation.

Operations include:

* Removing currency formatting issues
* Converting data types
* Standardizing dates
* Cleaning inconsistent values

Example:

Before:

```
â‚¹12000
```

After:

```
12000
```

Output format:

```
Parquet
```

---

### 4. Validation Layer

The validation engine checks data quality before migration.

Validation examples:

* Missing values
* Invalid records
* Data consistency checks

Validation reports are generated after processing.

---

### 5. Gold Layer

The Gold layer prepares data according to the destination system schema.

Example transformation:

Source:

```
invoice_id
cust_id
invoice_amt
txn_date
```

Destination:

```
DocNumber
CustomerRef
Amount
TxnDate
```

This layer represents the final migration-ready dataset.

---

## Project Structure

```
erp-migration-pipeline/

│
├── app/
│   ├── main.py
│   └── routes/
│
├── ingestion/
│   └── ingest.py
│
├── transformations/
│   ├── silver_transform.py
│   ├── gold_transform.py
│   └── configs/
│
├── validation/
│   └── validate.py
│
├── load/
│   └── load_to_quickbooks.py
│
├── utils/
│   └── logger.py
│
├── run_pipeline.py
│
├── requirements.txt
│
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Mahesh18jagtap/erp-migration-pipeline.git
```

Navigate into the project:

```bash
cd erp-migration-pipeline
```

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Running the Pipeline

Start the FastAPI source system:

```bash
uvicorn app.main:app --reload
```

Run the complete migration pipeline:

```bash
python run_pipeline.py
```

Pipeline execution:

```
Ingestion
    ↓
Silver Transformation
    ↓
Validation
    ↓
Gold Transformation
```

---

## Future Cloud Implementation

The current project runs locally.

A production cloud implementation would use:

```
ERP API
   |
   |
Python ETL Application
   |
   |
AWS S3 Bronze Zone
   |
   |
AWS Glue / Spark Transformation
   |
   |
AWS S3 Silver Zone
   |
   |
Validation Engine
   |
   |
AWS S3 Gold Zone
   |
   |
QuickBooks Online API
```

Possible cloud services:

* AWS S3 for data lake storage
* AWS Glue for ETL processing
* AWS Lambda for automation
* CloudWatch for monitoring

---

## Learning Outcomes

Through this project, I gained practical experience with:

* Building ETL pipelines
* Working with REST APIs
* Data transformation using Python
* Schema mapping during migrations
* Data quality validation
* Designing layered data architectures
* Automating data workflows

---

## Author

Mahesh Jagtap

GitHub:
https://github.com/Mahesh18jagtap

