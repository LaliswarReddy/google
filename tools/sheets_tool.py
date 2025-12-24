import os
import datetime

SHEET_LOG_PATH = os.path.join(os.path.dirname(__file__), 'mock_tracking_sheet.log')

def update_tracking_sheet(cl_id, decision, reason):
    """
    Simulates updating the Google Sheet.
    Writes to a local log file instead.
    """
    print(f"[Sheets] Updating tracking sheel for CL {cl_id} -> {decision}")
    
    entry = f"{datetime.datetime.now()} | CL: {cl_id} | Decision: {decision} | Reason: {reason}\n"
    
    with open(SHEET_LOG_PATH, "a") as f:
        f.write(entry)
    
    return True
