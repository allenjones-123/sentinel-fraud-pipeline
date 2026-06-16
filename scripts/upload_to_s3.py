import boto3
import os

def upload_raw_to_cloud():
    # Make sure your local terminal has AWS CLI credentials configured 
    # (or you've set up environment variables AWS_ACCESS_KEY_ID / AWS_SECRET_ACCESS_KEY)
    s3 = boto3.client('s3')
    bucket_name = "sentinel-fraud-lake-alanjames"
    local_file = os.path.join("scripts", "raw_transaction_logs.json")
    cloud_destination_path = "raw-logs/batch_2026_06.json"
    
    print("☁️ Shipping raw transaction logs directly to AWS S3 Data Lake...")
    s3.upload_file(local_file, bucket_name, cloud_destination_path)
    print("🚀 Upload complete! AWS S3 has triggered Lambda to parse data into analytics tables.")

if __name__ == "__main__":
    upload_raw_to_cloud()