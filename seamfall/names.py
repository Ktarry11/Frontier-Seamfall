"""What the player calls their own character. Lines are written with "Joss", and that gets swapped for the real name."""
DEFAULT = "Joss"
LONGEST = 12
TAKEN = ("Hugo", "Wyatt", "Oliver", "Tarek", "Freja", "Nell", "Ruth", "Abel", "Rusk", "Corrin")
you = DEFAULT


def call(name):
    global you
    you = name if good(name) else DEFAULT


def good(name):
    return isinstance(name, str) and 0 < len(name.strip()) <= LONGEST and name not in TAKEN and all(c.isalpha() or c in " -'" for c in name)


def fill(words):
    return words.replace(DEFAULT, you) if you != DEFAULT else words
