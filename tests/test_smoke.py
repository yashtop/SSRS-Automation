import pytest

def test_import_celery_app_and_agents(monkeypatch):
    """
    Tests that the Celery app and all agent modules can be imported without errors.
    This is a critical smoke test to catch syntax errors, circular dependencies,
    or issues with how the Celery app discovers tasks.
    """
    # Mock all required environment variables to ensure modules can be imported
    # without a real .env file or configured environment.
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    monkeypatch.setenv("MINIO_URL", "http://minio:9000")
    monkeypatch.setenv("MINIO_ACCESS_KEY", "key")
    monkeypatch.setenv("MINIO_SECRET_KEY", "secret")

    try:
        from src.orchestration.celery_app import app
        from src.agents import dataset_agent, rendering_agent, compliance_agent, regression_agent, ui_workflow_agent, audit_agent

        assert app is not None
        # Check that Celery has discovered the placeholder tasks
        assert "dva.validate_dataset" in app.tasks
        assert "rra.render_report" in app.tasks
        assert "ca.check_compliance" in app.tasks
        assert "ra.perform_regression_check" in app.tasks
        assert "uwa.simulate_ui_workflow" in app.tasks
        assert "ala.log_final_result" in app.tasks

    except ImportError as e:
        pytest.fail(f"Failed to import a core application component or agent: {e}")


def test_import_common_utilities(monkeypatch):
    """
    Tests that common utility modules (db, storage) can be imported and initialized.
    """
    # Mock environment variables for the test run
    monkeypatch.setenv("DATABASE_URL", "sqlite:///:memory:")
    monkeypatch.setenv("MINIO_URL", "http://minio:9000")
    monkeypatch.setenv("MINIO_ACCESS_KEY", "key")
    monkeypatch.setenv("MINIO_SECRET_KEY", "secret")

    try:
        from src.common import db
        from src.common import storage

        # Check that the singletons/clients were initialized
        assert db.engine is not None
        assert storage.storage_client is not None
        # The s3 client inside is initialized even if the connection is not made
        assert storage.storage_client.s3 is not None, "S3 client should be initialized"

    except (ImportError, ValueError) as e:
        pytest.fail(f"Failed to import or initialize a common utility: {e}")
