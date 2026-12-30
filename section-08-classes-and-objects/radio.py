class Radio:
    def __init__(self):
        self._volume = 5

    @property
    def volume(self):
        return self._volume

    @volume.setter
    def volume(self, value):
        self._volume = value

radio = Radio()
radio.volume = 8
print("Volume:", radio.volume)
