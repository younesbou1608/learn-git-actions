# hello.py
# Petit script pour tester Git workflow

def say_hello(name):
    """Retourne un message de salutation"""
    return f"Bonjour {name}, bienvenue dans Git !"


if __name__ == "__main__":
    message = say_hello("Younes")
    print(message)