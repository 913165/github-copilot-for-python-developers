def has_name(names, wanted):
    for name in names:
        if name == wanted:
            return True
    return False

print(has_name(["Emma", "Jack"], "Jack"))
