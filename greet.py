def greet(name):
    return f"Hello, {name}!"


def farewell(name):
    return f"Goodbye, {name}!"


def shout(name):
    return greet(name).upper()


def whisper(name):
    return greet(name).lower()
