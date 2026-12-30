class Guitar:
    def play(self):
        return "Strum strum"


class Drums:
    def play(self):
        return "Boom boom"


class Piano:
    def play(self):
        return "Pling pling"


def concert(instruments):
    for instrument in instruments:
        print(f"{instrument.__class__.__name__}: {instrument.play()}")


concert([Guitar(), Drums(), Piano()])
