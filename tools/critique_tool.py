# Mock Data Store for Testing
MOCK_CLS = {
    "837231917": {
        "description": "Fixing P0 bug 12345600 logic in payment gateway. Critical fix.",
        "files": ["payments/core.py"],
        "comments": [{"author": "qa_lead", "content": "QA Note: Yes. Verify ASAP.", "timestamp": "2023-10-27"}]
    },
    "837733402": {
        "description": "Fixing typo in README file. No code changes.",
        "files": ["README.md"],
        "comments": [{"author": "dev", "content": "Just a typo fix.", "timestamp": "2023-10-28"}]
    },
    "999999999": {
        "description": "Implementing new experimental UI feature for dark mode.",
        "files": ["ui/styles.css", "ui/theme.js"],
        "comments": []
    }
}

def search_critique(cl_id: str) -> dict:
    """
    Searches Critique for CL metadata.
    """
    data = MOCK_CLS.get(str(cl_id), {
        "description": f"Generic CL {cl_id} description.",
        "files": ["generic.py"],
        "comments": []
    })
    
    return {
        "cl_id": cl_id,
        "author": "user@google.com",
        "description": data["description"],
        "status": "PENDING",
        "files": data["files"]
    }

def get_cl_comments(cl_id: str) -> list:
    """
    Fetches comments from the CL.
    """
    data = MOCK_CLS.get(str(cl_id))
    if data:
        return data["comments"]
    return [
        {"author": "reviewer@google.com", "content": "LGTM", "timestamp": "2023-10-27T10:00:00Z"}
    ]

def post_comment(cl_id: str, message: str) -> dict:
    """
    Posts a comment to the CL.
    """
    print(f"[Critique] Posting comment on {cl_id}: {message}")
    return {"status": "success", "id": "comment_999"}
