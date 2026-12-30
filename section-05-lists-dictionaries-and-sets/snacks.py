snacks = ["tea", "banana", "kiwi", "strawberry", "fig"]

print([snack.upper() for snack in snacks])
print([snack for snack in snacks if len(snack) > 4])
print(["long" if len(snack) > 4 else "short" for snack in snacks])
print({snack: len(snack) for snack in snacks})
print(sorted({snack[0] for snack in snacks}))
