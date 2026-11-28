"""Optional upload of raw and aggregate files to AWS S3 using configured credentials."""
import boto3
from config import S3_BUCKET, RAW_FILE, SUMMARY_FILE

def upload():
    if not S3_BUCKET:
        raise RuntimeError("Set S3_BUCKET environment variable.")
    s3 = boto3.client("s3")  # Uses AWS profile/environment/instance role credentials.
    for path, key in [
        (RAW_FILE, "raw/incidents.csv"),
        (SUMMARY_FILE, "processed/area_time_summary.csv")
    ]:
        s3.upload_file(str(path), S3_BUCKET, key)
        print(f"Uploaded {path.name} -> s3://{S3_BUCKET}/{key}")

if __name__ == "__main__":
    upload()
