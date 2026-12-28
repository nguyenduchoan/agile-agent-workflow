"""Display a stopwatch duration as minutes and seconds."""


def display(seconds: int) -> str:
    """Render nonnegative integral seconds as MM:SS, allowing minutes over 99."""
    if seconds < 0:
        raise ValueError("negative duration")
    minutes = seconds // 60 if seconds > 60 else 0
    return f"{minutes:02d}:{seconds - minutes * 60:02d}"
