# Crime Pattern Analytics & Hotspot Dashboard

## About the Project

Crime Pattern Analytics is a data analytics project built using Python and Big Data technologies. The project works with fictional crime incident data to understand how incidents vary across different areas and time periods.

The main goal is to build a data pipeline that takes raw data, cleans and processes it, stores it in SQL and NoSQL databases, and displays the results through an interactive dashboard.

I developed this project to get practical experience with data processing, database management, PySpark and data visualization.

## Technologies Used

- **Python:** Data generation, cleaning and processing
- **Pandas:** Data manipulation and analysis
- **PostgreSQL:** Storing structured incident records
- **MongoDB:** Storing incident data in document format
- **PySpark:** Processing and aggregating data
- **Streamlit:** Building the interactive dashboard
- **SQL:** Querying and managing structured data

## Project Workflow

The project follows these steps:

1. Generate sample crime incident records using Python.
2. Clean the raw data and handle missing or inconsistent values using Pandas.
3. Store the cleaned records in PostgreSQL.
4. Store incident documents in MongoDB.
5. Use PySpark to aggregate data by area and time.
6. Display the processed results through a Streamlit dashboard.

## Project Architecture

```text
       Synthetic Incident Data
                 |
                 v
          Python / Pandas
          Data Cleaning
                 |
          +------+------+
          |             |
          v             v
      PostgreSQL      MongoDB
          |
          v
        PySpark
     Data Aggregation
          |
          v
     Processed Data
          |
          v
   Streamlit Dashboard
```

## Getting Started

### 1. Clone the Repository

```powershell
git clone https://github.com/rishika-deshmukh08/CrimePatternAnalytics.git
cd CrimePatternAnalytics
```

### 2. Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the required libraries:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Generate Sample Data

Run the following command to generate fictional incident records:

```powershell
python -m src.generate_data
```

The generated CSV file is saved in `data/raw/incidents.csv`.

### 4. Clean and Process Data

```powershell
python -m src.clean_data
```

This step cleans the data and generates processed files inside `data/processed/`.

### 5. Run the Dashboard

```powershell
streamlit run app.py
```

Once the command runs, open the local URL displayed in the terminal to view the dashboard.

## Database Setup

### PostgreSQL

Create a database named `crime_analytics` and execute the schema file:

```powershell
psql -U postgres -d crime_analytics -f sql/schema.sql
```

Set the database connection string:

```powershell
$env:POSTGRES_URL="postgresql+psycopg2://postgres:YOUR_PASSWORD@localhost:5432/crime_analytics"
```

Load the cleaned records:

```powershell
python -m src.load_postgres
```

### MongoDB

Make sure MongoDB is running, then configure the connection:

```powershell
$env:MONGODB_URI="mongodb://localhost:27017/"
```

Load the records:

```powershell
python -m src.load_mongodb
```

PostgreSQL is used for structured records, while MongoDB stores the records as flexible documents.

## PySpark Processing

Make sure Java 17 is installed and `JAVA_HOME` is configured.

Run:

```powershell
python -m src.spark_aggregate
```

PySpark processes the incident data and creates area-wise and time-wise aggregates.

## Project Structure

```text
CrimePatternAnalytics/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   └── processed/
│
├── sql/
│   └── schema.sql
│
├── src/
│   ├── generate_data.py
│   ├── clean_data.py
│   ├── load_postgres.py
│   ├── load_mongodb.py
│   └── spark_aggregate.py
│
└── tests/
    └── test_pipeline.py
```

## Sample Data

The project currently uses fictional incident records generated for learning and testing purposes.

Some of the fields included are:

| Field | Description |
|---|---|
| incident_id | Unique ID for each incident |
| incident_date | Date of the incident |
| incident_time | Time of the incident |
| area | Area label |
| incident_type | Type of incident |
| latitude | Fictional latitude |
| longitude | Fictional longitude |
| source | Source category of the sample record |

## What I Learned

While working on this project, I got practical experience with:

- Reading, cleaning and processing CSV data using Python and Pandas.
- Working with relational and NoSQL databases.
- Writing SQL queries and managing database records.
- Using PySpark for data aggregation.
- Connecting processed data to a Streamlit dashboard.
- Understanding how different stages of a data pipeline work together.

## Current Limitations

- The dataset contains fictional records, not actual police or government data.
- The analysis focuses on incident counts and patterns, not population-adjusted crime rates.
- Results may differ if real-world data is used.
- The current project is intended for learning and exploratory analysis, not real-world law enforcement decisions.

## Future Improvements

- Work with larger datasets.
- Add more interactive filters and visualizations.
- Improve the data pipeline with automated execution.
- Explore cloud-based storage and processing.
- Add more detailed trend analysis.

---
