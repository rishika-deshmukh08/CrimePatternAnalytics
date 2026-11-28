"""Aggregate synthetic records using Apache Spark."""
from pyspark.sql import SparkSession
from pyspark.sql.functions import hour, to_timestamp, count
from config import CLEAN_FILE, PROCESSED_DIR

def run():
    spark = (SparkSession.builder.appName("CrimePatternAggregate")
             .master("local[*]").getOrCreate())
    df = spark.read.option("header", True).option("inferSchema", True).csv(str(CLEAN_FILE))
    # incident_time is read as text; parse it to extract the hour.
    timed = df.withColumn("time_ts", to_timestamp("incident_time", "HH:mm:ss"))
    result = (timed.groupBy("area", hour("time_ts").alias("hour"))
              .agg(count("*").alias("reported_incident_count"))
              .orderBy("area", "hour"))
    output = str(PROCESSED_DIR / "spark_area_time_summary")
    result.coalesce(1).write.mode("overwrite").option("header", True).csv(output)
    print(f"Spark aggregation saved to {output}")
    spark.stop()

if __name__ == "__main__":
    run()
