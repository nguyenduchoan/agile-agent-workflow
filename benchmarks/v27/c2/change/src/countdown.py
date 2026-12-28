"""Display a stopwatch duration as minutes and seconds."""


def display(seconds: int) -> str:
    """Render nonnegative integral seconds as MM:SS, allowing minutes over 99."""
    if seconds < 0:
        raise ValueError("negative duration")
    minutes, remainder = divmod(seconds, 60)
    return f"{minutes:02d}:{remainder:02d}"
