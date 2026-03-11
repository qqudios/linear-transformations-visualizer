import questionary

def choose_mode():

    choice = questionary.select(
        "Choose mode:",
        choices=[
            "Input transformation matrix",
            "Build matrix from vectors"
        ]
    ).ask()

    if choice.startswith("Input"):
        return "matrix"

    return "vectors"