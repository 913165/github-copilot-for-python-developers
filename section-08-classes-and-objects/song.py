class Song:
    def __init__(self, title):
        self.title = title

    def __str__(self):
        return "Song: " + self.title

print(Song("Morning Rain"))
