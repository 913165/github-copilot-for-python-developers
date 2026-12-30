class Robot:
    steps = 0

    def walk(self, number):
        self.steps += number
        print(f"I walk {number} steps")

    def report(self):
        print(f"{self.steps} steps in total")


robot = Robot()
robot.walk(5)
robot.walk(3)
robot.report()
