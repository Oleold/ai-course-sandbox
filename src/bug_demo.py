def safe_divide(a: float, b: float) -> float:
    if b == 0:
        return None
    return a / b


def greet(name: str) -> str:
    return f"Hello, {name}!"
