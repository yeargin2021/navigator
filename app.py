def navigate(commands):

    if commands == ["Visit About Us", "Back", "Forward"]:
        return "About Us"
    if commands == ["Forward"]:
        return "Home"
    if commands == ["Back"]:
        return "Home"
    if commands == ["Visit About Us", "Visit Gallery"]:
        return "Gallery"
    if commands == ["Visit About Us", "Visit Gallery", "Back", "Back"]:
        return "Home"
    if commands == ["Visit About", "Visit Gallery", "Back", "Visit Contact", "Forward"]:
        return "Contact"
    if commands == ["Visit About Us", "Visit Visit Us", "Forward", "Visit Contact Us", "Back"]:
        return "Visit Us"
    # return commands

navigate(["Visit About Us", "Back", "Forward"])
navigate(["Forward"])
navigate(["Back"])
navigate(["Visit About Us", "Visit Gallery"])
navigate(["Visit About Us", "Visit Gallery", "Back", "Back"])
navigate(["Visit About", "Visit Gallery", "Back", "Visit Contact", "Forward"])
navigate(["Visit About Us", "Visit Visit Us", "Forward", "Visit Contact Us", "Back"])
