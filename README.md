![Python](https://img.shields.io/badge/Python-3.12-3776AB)
![SQLite3](https://img.shields.io/badge/Database-SQLite3-003B57)
![Pytest](https://img.shields.io/badge/Testing-Pytest-0A9EDC)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED)

[![Qualification](https://github.com/CompileMyLife/Automated-SQL-Data-Quality-Test-Framework/actions/workflows/qualification.yml/badge.svg)](https://github.com/CompileMyLife/Automated-SQL-Data-Quality-Test-Framework/actions)

[![Live Report](https://img.shields.io/badge/Qualification-Live_Report-blue)](https://CompileMyLife.github.io/Automated-SQL-Data-Quality-Test-Framework/)

[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
# Automated SQL Data Quality Test Framework

## Overview

An automated database qualification and data quality testing framework developed using Python, SQL, SQLite3, and Pytest. The framework is designed to identify data inconsistencies, integrity violations, schema discrepancies, and business logic anomalies within a relational database.

The project utilizes the Brazilian E-Commerce Public Dataset provided by Olist, containing approximately 1.65 million records across nine related datasets. The data is retrieved programmatically using KaggleHub and imported into a local SQLite database.

The framework integrates Docker and GitHub Actions to automate database initialization, regression testing, qualification reporting, and deployment of test results through GitHub Pages.

## Project Objectives

- Develop a scalable and reusable SQL-based data validation framework.
- Automate relational database qualification using parameterized Pytest test cases.
- Identify data completeness, uniqueness, and referential integrity violations.
- Validate cross-table relationships and e-commerce business requirements.
- Evaluate the effectiveness of validation logic through controlled defect injection.
- Measure database query execution performance.
- Establish a reproducible testing environment using Docker.
- Automate qualification execution and report deployment through a CI/CD pipeline.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Test automation and framework development |
| SQL | Database validation and reconciliation |
| SQLite3 | Relational database management |
| Pandas | Dataset ingestion and transformation |
| KaggleHub | Automated dataset retrieval |
| Pytest | Automated qualification and regression testing |
| Pytest-HTML | Interactive HTML qualification reports |
| Docker | Containerized testing environment |
| GitHub Actions | CI/CD pipeline orchestration |
| GitHub Pages | Qualification report deployment |
| Git | Version control |

## Dataset

The framework utilizes the [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce), which contains anonymized commercial records associated with customers, orders, products, sellers, payments, reviews, and geographical locations.

### Database Tables

| Table | Description | Records |
|---|---|---:|
| customers | Customer identifiers and geographical information | 99,441 |
| orders | Order statuses and lifecycle timestamps | 99,441 |
| order_items | Purchased products, sellers, prices, and freight values | 112,650 |
| order_payments | Payment methods, installments, and transaction values | 103,886 |
| order_reviews | Customer ratings and feedback | 99,224 |
| products | Product categories, dimensions, and attributes | 32,951 |
| sellers | Seller identifiers and geographical information | 3,095 |
| geolocation | ZIP code prefixes and geographical coordinates | 1,000,163 |
| product_category_name_translation | Product category translations | 71 |
| **Total** | | **1,650,922** |

Record counts correspond to the commonly used Olist dataset release and may vary depending on the downloaded version.

The dataset and generated SQLite database are not distributed with this repository. They are retrieved and generated dynamically during framework initialization.

## Framework Architecture

```text
                 Olist Dataset (KaggleHub)
                            |
                            v
                    Dataset Retrieval
                            |
                            v
                    Pandas Data Ingestion
                            |
                            v
                    SQLite3 Database
                            |
                            v
                 Pytest Qualification Suites
                            |
             +--------------+--------------+
             |              |              |
             v              v              v
        Data Quality     Business       Defect
         Validation       Rules        Detection
             |              |              |
             +--------------+--------------+
                            |
                            v
                  HTML and XML Reports
                            |
                            v
                     GitHub Actions
                            |
                            v
                      GitHub Pages
```

The framework separates database initialization, data ingestion, test execution, and qualification reporting to improve maintainability and reproducibility.

## Test Coverage

The current qualification framework contains 117 collected parameterized test cases distributed across multiple testing categories.

| Qualification Suite | Description |
|---|---|
| Database Connectivity | Verifies database accessibility, SQL execution, and physical database integrity. |
| Schema Validation | Verifies expected database tables and column definitions. |
| Data Ingestion | Validates expected record counts following dataset ingestion. |
| Data Completeness | Identifies missing and NULL values in database fields. |
| Data Uniqueness | Detects duplicate identifiers and uniqueness violations. |
| Referential Integrity | Identifies orphan records and inconsistent cross-table references. |
| Data Validity | Validates numerical ranges, accepted values, and categorical domains. |
| Business Rules | Evaluates data against expected e-commerce business requirements. |
| Temporal Integrity | Validates chronological relationships between order lifecycle timestamps. |
| Data Reconciliation | Compares financial values across order items and payment records. |
| Transaction Integrity | Verifies transaction rollback and primary key constraint behavior. |
| Defect Detection | Introduces controlled invalid records and verifies their detection. |
| Performance | Measures the execution time of relational database queries. |

### Parameterized Testing

Pytest parameterization is used to execute reusable validation logic against multiple database tables, columns, and input values.

For example, completeness validation is performed independently for each configured table-column combination, providing granular test results and reducing redundant test implementations.

### Defect Injection

Controlled defects are introduced into isolated in-memory SQLite databases to evaluate the correctness of validation logic.

These scenarios include invalid review scores, boundary value violations, NULL values, and false-positive detection.

The original Olist database remains unaffected by these tests.

### Cross-Table Reconciliation

Financial reconciliation is performed by comparing aggregated order item prices and freight charges against recorded payment values.

SQL Common Table Expressions (CTEs), joins, and aggregate functions are used to identify discrepancies between related tables.

## Repository Structure

```text
Automated-SQL-Data-Quality-Test-Framework/
|
|-- .github/
|   `-- workflows/
|       `-- qualification.yml
|
|-- database/
|   `-- olist.db
|
|-- src/
|   |-- database.py
|   `-- populate.py
|
|-- tests/
|   |-- conftest.py
|   |-- test_connection.py
|   |-- test_schema.py
|   |-- test_ingestion.py
|   |-- test_completeness.py
|   |-- test_uniqueness.py
|   |-- test_referential_integrity.py
|   |-- test_data_validity.py
|   |-- test_business_rules.py
|   |-- test_temporal_integrity.py
|   |-- test_reconciliation.py
|   |-- test_transactions.py
|   |-- test_defect_detection.py
|   `-- test_performance.py
|
|-- docs/
|   |-- index.html
|   `-- index.xml
|
|-- Dockerfile
|-- run_qualifications
|-- pytest.ini
|-- requirements.txt
|-- .dockerignore
|-- .gitignore
|-- LICENSE
`-- README.md
```

The database and qualification reports are generated during execution.

## Installation and Local Execution

### Prerequisites

- Python 3
- Git
- pip
- Internet connection for initial dataset retrieval
- Docker (optional for local execution)

### 1. Clone the Repository

```bash
git clone https://github.com/CompileMyLife/Automated-SQL-Data-Quality-Test-Framework.git

cd Automated-SQL-Data-Quality-Test-Framework
```

### 2. Create a Virtual Environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the Database

```bash
python3 src/populate.py
```

The database initialization process performs the following operations:

1. Downloads the Olist dataset using KaggleHub.
2. Reads the CSV files using Pandas.
3. Preserves ZIP code prefixes containing leading zeros.
4. Creates the SQLite database.
5. Imports the records into their respective database tables.

The resulting database is stored at:

```text
database/olist.db
```

### 5. Execute the Qualification Suite

```bash
python3 -m pytest
```

Alternatively, execute the complete qualification process, including database initialization and report generation:

```bash
bash run_qualifications
```

## Selective Test Execution

Qualification categories are defined using Pytest markers configured in `pytest.ini`.

Individual qualification suites can be executed independently:

```bash
# Database smoke tests
python3 -m pytest -m smoke

# Schema validation
python3 -m pytest -m schema

# Data completeness
python3 -m pytest -m completeness

# Data uniqueness
python3 -m pytest -m uniqueness

# Referential integrity
python3 -m pytest -m integrity

# Defect detection
python3 -m pytest -m defect

# Performance qualification
python3 -m pytest -m performance
```

Multiple qualification suites can also be combined:

```bash
python3 -m pytest -m "completeness or uniqueness or integrity"
```

To display all available qualification categories:

```bash
python3 -m pytest --markers
```

To display all collected test cases:

```bash
python3 -m pytest --collect-only
```

To rerun previously failed test cases:

```bash
python3 -m pytest --lf
```

## Docker Execution

The framework is containerized using a Python 3.12 Linux image to provide a consistent and reproducible testing environment independent of the host operating system.

### Build the Docker Image

```bash
docker build -t qa-framework .
```

### Execute the Qualification Framework

```bash
mkdir -p docs

docker run --rm \
    -v "$(pwd)/docs:/app/docs" \
    qa-framework
```

The container automatically retrieves the dataset, initializes the SQLite database, executes the qualification suite, and generates test reports.

The volume mount preserves the generated reports after the container terminates.

### Execute an Individual Qualification Suite

```bash
docker run --rm \
    -v "$(pwd)/docs:/app/docs" \
    qa-framework -m schema
```

The SQLite database is generated inside the container rather than distributed within the Docker image.

## CI/CD Pipeline

GitHub Actions is used to automate framework execution and qualification report deployment.

The pipeline is designed to execute on pushes to the main branch, pull requests, and manually triggered workflow executions.

### Continuous Integration

The CI stage performs the following operations:

1. Checks out the repository.
2. Builds the Docker image.
3. Initializes the SQLite database using the Olist dataset.
4. Executes automated Pytest qualification suites.
5. Generates HTML and JUnit XML qualification reports.
6. Uploads qualification reports as workflow artifacts.

### Continuous Deployment

The CD stage packages the generated HTML qualification report and deploys it to GitHub Pages.

Deployment is restricted to the main branch to prevent unmerged pull requests from replacing the published qualification report.

Qualification reports can be published even when data validation tests fail, allowing identified data quality violations to remain visible without suppressing the CI failure status.

```text
                  Git Push / Pull Request
                            |
                            v
                   GitHub Actions Runner
                            |
                            v
                     Docker Image Build
                            |
                            v
                    Database Initialization
                            |
                            v
                    Pytest Qualification
                            |
                            v
                    Qualification Reports
                       /            \
                      v              v
               Workflow Artifacts   GitHub Pages
```

## Qualification Reports

The framework generates two report formats:

| Report | Description |
|---|---|
| `docs/index.html` | Self-contained, interactive HTML qualification report |
| `docs/index.xml` | Machine-readable JUnit XML qualification report |

Qualification reports provide:

- Total collected test cases.
- Passed, failed, skipped, and erroneous test cases.
- Individual test execution durations.
- Detailed assertion failure messages.
- Parameterized test identifiers.
- Test execution environment information.

### Live Qualification Report

[View the latest qualification report](https://CompileMyLife.github.io/Automated-SQL-Data-Quality-Test-Framework/)

The report is automatically updated through the GitHub Actions deployment pipeline when a report is successfully generated and deployed from the main branch.

## Data Quality and Regression Testing

The framework distinguishes between failures caused by actual data quality violations and errors caused by database initialization or testing infrastructure.

A failed qualification test does not necessarily indicate a defect within the testing framework. Real-world datasets may contain existing inconsistencies, missing values, or business logic anomalies.

Controlled defect injection is therefore used alongside real-world dataset qualification to evaluate whether the validation logic correctly detects known invalid records.

Database-dependent qualification tests utilize a read-only SQLite connection to prevent unintended modifications to the original dataset.

## Future Enhancements

- PostgreSQL support and cross-database compatibility testing.
- Expanded defect injection scenarios and boundary value coverage.
- Historical qualification baseline comparisons.
- Automated detection of newly introduced data quality regressions.
- Query optimization and indexed versus non-indexed performance benchmarking.
- Parallel qualification suite execution through GitHub Actions matrix jobs.
- Configurable SQL validation rules for additional datasets.
- Explicit relational schema definitions with primary and foreign key constraints.
- Versioned qualification reports.

## License

The original source code in this repository is licensed under the MIT License. See the `LICENSE` file for details.

### Third-Party Dataset Attribution

This project utilizes the Brazilian E-Commerce Public Dataset provided by Olist.

- **Data provider:** Olist
- **Dataset:** Brazilian E-Commerce Public Dataset
- **Source:** https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
- **Dataset license:** CC BY-NC-SA 4.0
- **License information:** https://creativecommons.org/licenses/by-nc-sa/4.0/

The MIT License applies to the original framework source code and does not extend to the Olist dataset or its adapted versions.

The dataset is retrieved dynamically for personal, educational, and non-commercial data quality testing purposes. The original dataset and generated databases are not distributed with this repository.

This project is independently developed and is not affiliated with or endorsed by Olist.
