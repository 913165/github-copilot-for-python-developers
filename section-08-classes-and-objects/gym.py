from dataclasses import dataclass
from enum import Enum


class Plan(Enum):
    BASIC = 4
    PLUS = 12


@dataclass
class Member:
    name: str
    plan: Plan
    visits: int = 0

    @property
    def visits_left(self):
        return self.plan.value - self.visits


class NoVisitsLeft(Exception):
    pass


class Gym:
    def __init__(self, name):
        self.name = name
        self.members = {}

    def __len__(self):
        return len(self.members)

    def __str__(self):
        return f"{self.name}: {len(self)} members"

    def add(self, member):
        self.members[member.name] = member

    def new_month(self):
        for member in self.members.values():
            member.visits = 0

    def check_in(self, name):
        if name not in self.members:
            raise ValueError(f"{name} is not a member")
        member = self.members[name]
        if member.visits_left <= 0:
            raise NoVisitsLeft(f"{name} has no visits left")
        member.visits += 1
        print(f"Welcome {name}, {member.visits_left} visits left")


gym = Gym("City Gym")
gym.add(Member("Emma", Plan.BASIC))
gym.add(Member("Jack", Plan.PLUS))

for _ in range(5):
    try:
        gym.check_in("Emma")
    except NoVisitsLeft as error:
        print(error)

gym.check_in("Jack")
print(gym)
gym.new_month()
gym.check_in("Emma")
