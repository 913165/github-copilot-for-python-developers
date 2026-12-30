from dataclasses import dataclass, field, FrozenInstanceError


@dataclass(frozen=True, order=True)
class Parcel:
    kilos: int
    city: str


@dataclass
class Van:
    driver: str
    parcels: list[Parcel] = field(default_factory=list)


van = Van("Jack")
van.parcels.extend([Parcel(8, "Oslo"), Parcel(3, "Paris"), Parcel(5, "Rome")])
print(sorted(van.parcels))

try:
    van.parcels[0].kilos = 1
except FrozenInstanceError as error:
    print(type(error).__name__)
