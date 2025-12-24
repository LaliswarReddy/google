def get_bug(bug_id: str) -> dict:
    """
    Fetches bug details from Buganizer.
    """
    print(f"[Buganizer] Fetching bug {bug_id}")
    return {
        "bug_id": bug_id,
        "priority": "P0" if bug_id.endswith("00") else "P2", # Mock logic
        "title": "Payment gateway timeout",
        "component": "Payments > Backend",
        "status": "ASSIGNED"
    }

def create_bug(title: str, priority: str = "P2") -> dict:
    """
    Creates a new bug.
    """
    print(f"[Buganizer] Creating bug: {title} ({priority})")
    return {"bug_id": "98765432", "status": "NEW"}

def add_hotlists_to_bug(bug_id: str, hotlists: list) -> dict:
    """
    Adds hotlists to a bug.
    """
    print(f"[Buganizer] Added hotlists {hotlists} to Bug {bug_id}")
    return {"status": "success"}
