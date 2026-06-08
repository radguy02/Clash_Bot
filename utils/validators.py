ALLOWED_CHARS = set("0289PYLQGRJCUV") #apparantly

def validate_player_tag(tag: str) -> tuple[bool, str]:
    if not tag:
        return False, "Player ID cannot be empty"

    tag = tag.strip().upper()

    if not tag.startswith("#"):
        tag = "#" + tag
    core = tag[1:]

    if len(core) < 3 or len(core) > 12:
        return False, "Invalid length of Player ID"

    if any(c not in ALLOWED_CHARS for c in core):
        return False, "Player ID contains invalid characters"

    return True, tag