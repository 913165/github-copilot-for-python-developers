class TooHeavyError(Exception):
    pass

try:
    raise TooHeavyError("Only 20 kilos, please")
except TooHeavyError as error:
    print(error)
except Exception:
    print("Something went wrong")
