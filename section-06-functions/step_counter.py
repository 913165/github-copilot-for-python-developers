total_steps = 0


def walk(total, steps):
    return total + steps


def show_total(total):
    print(f"Total: {total}")


total_steps = walk(total_steps, 2000)
show_total(total_steps)
total_steps = walk(total_steps, 3500)
show_total(total_steps)
