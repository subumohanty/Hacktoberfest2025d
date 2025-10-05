def human_size(num: int, suffix: str = "B") -> str:
    for unit in ["", "K", "M", "G", "T", "P", "E"]:
        if abs(num) < 1024.0:
            return f"{num:3.1f}{unit}{suffix}"
        num /= 1024.0
    return f"{num:.1f}Y{suffix}"
