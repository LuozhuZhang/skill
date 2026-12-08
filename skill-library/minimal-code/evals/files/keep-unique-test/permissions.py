def can_edit(user: dict, doc: dict) -> bool:
    if user["role"] == "admin":
        return True
    if doc["locked"]:
        return False
    return doc["owner"] == user["id"] or user["id"] in doc["editors"]
