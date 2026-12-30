class Lamp:
    is_on = False

    def switch(self):
        self.is_on = not self.is_on
        if self.is_on:
            print("The lamp is on")
        else:
            print("The lamp is off")


kitchen = Lamp()
bedroom = Lamp()

kitchen.switch()
kitchen.switch()
bedroom.switch()

print(kitchen.is_on)
print(bedroom.is_on)
