def greet(name: str) -> str:
    """Return a greeting message for the given name."""
    if not name:
        raise ValueError("Name cannot be empty")
    message = f"Hello, {name}!"
    print(message)
    return message


if __name__ == "__main__":
    greet("World")
