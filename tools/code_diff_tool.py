def get_code_diff_summary(cl_id: str) -> dict:
    """
    Returns a summary of file changes in the CL.
    """
    # Mock data
    return {"files_changed": ["main.py", "utils.py"], "insertions": 10, "deletions": 5, "summary": "Refactored main logic"}
