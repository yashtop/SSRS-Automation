from celery import Celery
from config import settings

# A list of modules to import when the Celery worker starts.
# This is how Celery discovers tasks defined in other files.
# We will create these agent files in a subsequent step.
AGENT_MODULES = [
    "src.agents.dataset_agent",
    "src.agents.rendering_agent",
    "src.agents.compliance_agent",
    "src.agents.regression_agent",
    "src.agents.ui_workflow_agent",
    "src.agents.audit_agent",
]

# Create the Celery application instance
app = Celery(
    "ssrs_testing_framework",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_RESULT_BACKEND,
    include=AGENT_MODULES,
)

# Optional configuration, see the Celery documentation for more options.
app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    # A default timeout for tasks to prevent them from running indefinitely
    task_time_limit=300, # 5 minutes
)

if __name__ == "__main__":
    # This allows running the worker directly for development, e.g.:
    # python -m src.orchestration.celery_app worker -l info
    app.start()
