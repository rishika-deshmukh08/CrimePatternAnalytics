# Crime Pattern Analytics & Hotspot Dashboard

An educational Big Data project inspired by the CCTNS / predictive-policing concepts in the supplied reading.

## Important scope and responsible-use boundary
This project uses **synthetic, fictional incident records only**. It analyzes aggregate reported-incident patterns by area and time. It does **not** predict individual offenders or victims, identify people, recommend arrests/surveillance, or claim that an area is inherently dangerous. A higher historical count can reflect reporting and recording differences, not necessarily a higher underlying crime rate. Outputs are exploratory decision-support indicators and must not be used for real-world enforcement decisions.

## What you will build
1. Generate a synthetic dataset of fictional incidents.
2. Clean and explore it with Python + Pandas.
3. Store structured records in PostgreSQL (SQL).
4. Store flexible incident documents in MongoDB (NoSQL).
5. Process larger files with PySpark (Big Data).
6. Optionally upload raw data and outputs to AWS S3.
7. View aggregate charts and an area/time heatmap in Streamlit.

## Architecture
Synthetic CSV -> Python validation/cleaning -> PostgreSQL + MongoDB
                                      -> PySpark aggregation -> aggregate CSV
                                      -> Streamlit dashboard

AWS S3 is an optional object-storage layer for raw and processed files.

## Requirements
- Python 3.10–3.12 recommended (PySpark compatibility is generally smoother here than with the newest Python releases).
- PostgreSQL 14+ (optional for first run)
- MongoDB Community or MongoDB Atlas (optional for first run)
- Java 17 (needed for local PySpark)
- AWS account and configured credentials (optional; never commit credentials)

## 1. Create environment (Windows PowerShell)
```powershell
cd CrimePatternAnalytics
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If Python 3.12 is not installed, install it first. You can still run the Pandas and Streamlit parts with a supported Python version; check PySpark compatibility if using a newer interpreter.

## 2. Generate fictional sample data
```powershell
python -m src.generate_data
```
Creates `data/raw/incidents.csv`.

## 3. Clean and explore
```powershell
python -m src.clean_data
```
Creates `data/processed/incidents_clean.csv` and `data/processed/area_time_summary.csv`.

## 4. Run the dashboard
```powershell
streamlit run app.py
```
Open the local URL shown in the terminal. The dashboard loads the generated aggregate files.

## 5. PostgreSQL (SQL)
Create a database, for example `crime_analytics`, then run:
```powershell
psql -U postgres -d crime_analytics -f sql/schema.sql
```
Set the connection string:
```powershell
$env:POSTGRES_URL="postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/crime_analytics"
python -m src.load_postgres
```
Do not put passwords directly in source code.

## 6. MongoDB (NoSQL)
Set:
```powershell
$env:MONGODB_URI="mongodb://localhost:27017/"
python -m src.load_mongodb
```
The collection stores flexible documents, while the SQL table stores typed relational rows.

## 7. PySpark processing
With Java 17 installed and `JAVA_HOME` configured:
```powershell
python -m src.spark_aggregate
```
Creates `data/processed/spark_area_time_summary/` (Spark output directory).

## 8. Optional AWS S3
Create an S3 bucket in your own AWS account and configure credentials using an AWS profile or environment variables. Never hard-code access keys.
```powershell
$env:AWS_PROFILE="your-profile"
$env:S3_BUCKET="your-unique-bucket-name"
python -m src.upload_s3
```
Uploads the raw CSV and processed aggregate CSV to the bucket.

## Project structure
```text
CrimePatternAnalytics/
├── app.py
├── requirements.txt
├── config.py
├── data/
│   ├── raw/
│   └── processed/
├── sql/schema.sql
├── src/
│   ├── generate_data.py
│   ├── clean_data.py
│   ├── load_postgres.py
│   ├── load_mongodb.py
│   ├── spark_aggregate.py
│   └── upload_s3.py
└── tests/test_pipeline.py
```

## Data dictionary
| Field | Meaning |
|---|---|
| incident_id | Fictional unique incident identifier |
| incident_date | Date in the synthetic dataset |
| incident_time | Local clock time |
| area | Fictional area label (Area_A to Area_F) |
| incident_type | Fictional category |
| latitude / longitude | Approximate fictional coordinates, not real locations |
| source | Synthetic reporting source |

## What to explain in your viva
- **Why Python/Pandas?** Cleaning, validation and exploratory analysis.
- **Why PostgreSQL?** Structured records, constraints, SQL queries and reliable relationships.
- **Why MongoDB?** Flexible JSON-like incident documents and metadata.
- **Why PySpark?** Distributed processing when the dataset becomes too large for a single-machine workflow.
- **Why S3?** Durable object storage for raw and processed data.
- **Why Streamlit?** A simple interactive dashboard without building a full frontend.

## Limitations and future improvements
- Synthetic data is only for demonstrating the pipeline; it is not evidence about actual crime.
- Counts are not population-adjusted rates.
- Reporting bias and missing data can distort patterns.
- A real deployment would require lawful data access, privacy impact assessment, security controls, independent bias audits, transparent methodology and human governance.
