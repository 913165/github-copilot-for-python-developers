winners = ("Emma", "Jack", "Olivia", "Oscar", "Grace")

gold, silver, bronze, *rest = winners

print("Gold:", gold)
print("Silver:", silver)
print("Bronze:", bronze)
print("Rest:", *rest)

gold, silver = silver, gold

print("Gold:", gold)
print("Silver:", silver)
