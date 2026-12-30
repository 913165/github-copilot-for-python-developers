class Playlist:
    def __init__(self, name):
        self.name = name
        self.songs = []

    def add(self, title):
        self.songs.append(title)

    def __str__(self):
        return f"{self.name}: {len(self)} songs"

    def __len__(self):
        return len(self.songs)

    def __contains__(self, title):
        return title in self.songs


playlist = Playlist("Road trip")
playlist.add("Blue Sky")
playlist.add("Night Bus")
playlist.add("Hello Sun")

print(playlist)
print(len(playlist))
print("Night Bus" in playlist)
