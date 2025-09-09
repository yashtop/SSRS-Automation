"""
Defines end-to-end testing workflows by chaining agent tasks together.

This module acts as the "Monitoring & Orchestration Agent (MOA)" by defining
the sequence and logic of test runs.
"""
from celery import chain
from src.agents.dataset_agent import validate_dataset
from src.agents.rendering_agent import render_report
from src.agents.compliance_agent import check_compliance
from src.agents.regression_agent import perform_regression_check
from src.agents.audit_agent import log_final_result

def financial_report_workflow(report_name: str, execution_id: str):
    """
    Defines the standard testing workflow for a financial report.

    This workflow executes the following sequence:
    1. Dataset Validation Agent (DVA)
    2. Report Rendering Agent (RRA)
    3. Compliance Agent (CA)
    4. Regression Agent (RA)
    5. Audit & Logging Agent (ALA)

    The output of each task is passed as the first argument to the next.
    """
    workflow = chain(
        # 1. DVA: Validate the underlying data for the report
        validate_dataset.s(report_name=report_name, execution_id=execution_id),

        # 2. RRA: Render the report to PDF. The result from DVA is passed as the first argument.
        render_report.s(report_name=report_name, execution_id=execution_id, render_format='PDF'),

        # 3. CA: Check the rendered PDF against compliance rules.
        check_compliance.s(execution_id=execution_id),

        # 4. RA: Compare the new output with the golden snapshot.
        perform_regression_check.s(report_name=report_name, execution_id=execution_id),

        # 5. ALA: Log the final outcome to the tamper-proof database.
        log_final_result.s(execution_id=execution_id)
    )

    return workflow

# For convenience, we can assign a workflow to a more generic name
# that the trigger script can easily call.
example_workflow = financial_report_workflow
