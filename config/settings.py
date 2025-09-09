import os
from dotenv import load_dotenv

# Load environment variables from a .env file if it exists.
# This is useful for local development without setting system-wide environment variables.
load_dotenv()

# --- Celery Configuration ---
# The message broker URL (e.g., Redis)
CELERY_BROKER_URL = os.getenv("CELERY_BROKER_URL", "redis://localhost:6379/0")
# The result backend URL (e.g., Redis or a database)
CELERY_RESULT_BACKEND = os.getenv("CELERY_RESULT_BACKEND", "redis://localhost:6379/0")

# --- Database Configuration (for Audit Logs) ---
# Example: "postgresql://user:password@host:port/dbname"
DATABASE_URL = os.getenv("DATABASE_URL")

# --- Storage Configuration (MinIO/S3) ---
MINIO_URL = os.getenv("MINIO_URL", "http://localhost:9000")
MINIO_ACCESS_KEY = os.getenv("MINIO_ACCESS_KEY")
MINIO_SECRET_KEY = os.getenv("MINIO_SECRET_KEY")
GOLDEN_SNAPSHOT_BUCKET = os.getenv("GOLDEN_SNAPSHOT_BUCKET", "golden-snapshots")
TEST_RESULTS_BUCKET = os.getenv("TEST_RESULTS_BUCKET", "test-results")

# --- SSRS Configuration ---
SSRS_URL = os.getenv("SSRS_URL")
SSRS_USER = os.getenv("SSRS_USER")
SSRS_PASSWORD = os.getenv("SSRS_PASSWORD")

# --- Notification Configuration ---
SLACK_WEBHOOK_URL = os.getenv("SLACK_WEBHOOK_URL")

# --- Security Configuration ---
# A secret key for signing audit logs, should be kept secret.
SIGNING_SECRET_KEY = os.getenv("SIGNING_SECRET_KEY", "default-secret-key-for-dev")
