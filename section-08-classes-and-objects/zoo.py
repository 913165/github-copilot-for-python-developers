class Lion:
    def speak(self):
        return "Roar"

class Snake:
    def speak(self):
        return "Hiss"

for animal in [Lion(), Snake()]:
    print(animal.speak())
