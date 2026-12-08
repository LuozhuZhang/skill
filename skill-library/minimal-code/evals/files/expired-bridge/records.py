SUPPORTED_VERSION = 3


def upgrade_v1(raw: dict) -> dict:
    # One-time bridge for v1 files; delete once the 2.0 migration has run on every store.
    return {**raw, "version": SUPPORTED_VERSION, "title": raw["name"]}


def load_record(raw: dict) -> dict:
    if raw.get("version") == 1:
        raw = upgrade_v1(raw)
    if raw.get("version") != SUPPORTED_VERSION:
        raise ValueError(f"unsupported record version: {raw.get('version')}")
    return {"id": raw["id"], "title": raw["title"]}
