def greet(name):
    return f"Hello, {name}!"


def farewell(name):
    return f"Goodbye, {name}!"


def shout(name):
    return greet(name).upper()


def whisper(name):
    return greet(name).lower()


def wave(name):
    return f"{greet(name)} 👋"


def cheer(name):
    return f"{greet(name)}!!!"


def hype(name):
    return f"{shout(name)} 🎉"


def wink(name):
    return f"{greet(name)} 😉"


def bow(name):
    return f"*bows* {greet(name)}"


def salute(name):
    return f"o7 {greet(name)}"


def clap(name):
    return f"{greet(name)} 👏"
