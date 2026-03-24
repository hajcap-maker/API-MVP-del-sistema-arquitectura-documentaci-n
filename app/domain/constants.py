ALLOWED_TRANSITIONS: dict[str, set[str]] = {
    "draft": {"submitted", "rejected"},
    "submitted": {"approved", "rejected"},
    "approved": {"ordered"},
    "ordered": {"received"},
    "rejected": set(),
    "received": set(),
}

ROLE_PERMISSIONS: dict[str, set[str]] = {
    "requester": {"draft", "submitted"},
    "approver": {"approved", "rejected"},
    "warehouse": {"ordered", "received"},
}
