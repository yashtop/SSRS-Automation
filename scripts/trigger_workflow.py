import sys
import os
import uuid

# This line adds the project root directory to Python's path.
# This allows the script to import modules from the `src` directory (e.g., `src.orchestration.workflows`)
# without having to install the package in editable mode.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

def main():
    """
    A simple command-line script to trigger a test workflow.
    This is a placeholder and will be connected to a real workflow later.

    Usage:
        python scripts/trigger_workflow.py <workflow_name> <report_name>
    """
    if len(sys.argv) < 3:
        print("Usage: python scripts/trigger_workflow.py <workflow_name> <report_name>")
        print("Example: python scripts/trigger_workflow.py rbi_basel_3 'Basel III Capital Adequacy'")
        sys.exit(1)

    workflow_name = sys.argv[1]
    report_name = sys.argv[2]
    execution_id = str(uuid.uuid4())

    print(f"Attempting to trigger workflow '{workflow_name}' for report: '{report_name}'...")
    print(f"Execution ID: {execution_id}")

    try:
        # We dynamically import the workflows module and get the specific workflow function.
        from src.orchestration import workflows

        if hasattr(workflows, workflow_name):
            workflow_func = getattr(workflows, workflow_name)

            # The workflow function is expected to be a Celery task or a function that returns one.
            # We call `.delay()` on it to send it to the Celery queue.
            result = workflow_func.delay(report_name, execution_id)

            print(f"Successfully triggered workflow. Task ID: {result.id}")
            print("You can monitor the task using Flower or the Celery logs.")
        else:
            print(f"Error: Workflow '{workflow_name}' not found in src/orchestration/workflows.py")
            print("Please ensure you have defined it.")

    except ImportError:
        print("\nError: Could not import 'src.orchestration.workflows'.")
        print("This is expected if the file or the workflow function within it hasn't been created yet.")
        print("This script will be fully functional once the workflow definitions are in place.")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
