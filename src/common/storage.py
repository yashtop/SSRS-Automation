import boto3
from botocore.client import Config
from botocore.exceptions import ClientError
from config import settings
import logging

class StorageClient:
    """A client for interacting with an S3-compatible object storage like MinIO."""

    def __init__(self):
        """Initializes the S3 client using configuration from settings."""
        if not all([settings.MINIO_URL, settings.MINIO_ACCESS_KEY, settings.MINIO_SECRET_KEY]):
            logging.error("MinIO environment variables are not fully set. Storage client will not be available.")
            self.s3 = None
            return

        self.s3 = boto3.client(
            "s3",
            endpoint_url=settings.MINIO_URL,
            aws_access_key_id=settings.MINIO_ACCESS_KEY,
            aws_secret_access_key=settings.MINIO_SECRET_KEY,
            config=Config(signature_version="s3v4"),
        )
        self.golden_bucket = settings.GOLDEN_SNAPSHOT_BUCKET
        self.results_bucket = settings.TEST_RESULTS_BUCKET

    def setup_buckets(self):
        """Creates the required buckets if they don't already exist."""
        if not self.s3:
            logging.warning("S3 client not initialized. Cannot set up buckets.")
            return

        for bucket in [self.golden_bucket, self.results_bucket]:
            try:
                self.s3.head_bucket(Bucket=bucket)
                logging.info(f"Bucket '{bucket}' already exists.")
            except ClientError as e:
                if e.response['Error']['Code'] == '404':
                    logging.info(f"Bucket '{bucket}' not found. Creating it...")
                    self.s3.create_bucket(Bucket=bucket)
                    logging.info(f"Bucket '{bucket}' created successfully.")
                else:
                    logging.error(f"Error checking for bucket {bucket}: {e}")

    def upload_file(self, bucket_name: str, file_path: str, object_name: str) -> bool:
        """Uploads a file to a specific object in an S3 bucket."""
        if not self.s3:
            return False
        try:
            self.s3.upload_file(file_path, bucket_name, object_name)
            logging.info(f"File '{file_path}' uploaded to '{bucket_name}/{object_name}'.")
            return True
        except ClientError as e:
            logging.error(f"Failed to upload {file_path} to {bucket_name}: {e}")
            return False

    def download_file(self, bucket_name: str, object_name: str, file_path: str) -> bool:
        """Downloads an object from an S3 bucket to a local file path."""
        if not self.s3:
            return False
        try:
            self.s3.download_file(bucket_name, object_name, file_path)
            logging.info(f"File '{object_name}' from bucket '{bucket_name}' downloaded to '{file_path}'.")
            return True
        except ClientError as e:
            logging.error(f"Failed to download {object_name} from {bucket_name}: {e}")
            return False

# Create a singleton instance of the client to be used across the application.
# This makes it easy to import and use the same configured client anywhere.
storage_client = StorageClient()

# NOTE: The automatic bucket setup on import has been removed.
# Why: This line was causing issues in testing environments, as it would
# attempt a network connection before tests could patch it.
# The application should now explicitly call `storage_client.setup_buckets()`
# at an appropriate startup point (e.g., in a Celery worker startup signal).
#
# storage_client.setup_buckets()
