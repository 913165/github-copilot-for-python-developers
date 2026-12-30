from db import connect


def change_price(name, price):
    connection = connect()
    cursor = connection.cursor()
    cursor.execute("UPDATE bikes SET price = %s WHERE name = %s", (price, name))
    changed = cursor.rowcount
    connection.commit()
    cursor.close()
    connection.close()
    return changed


for name, price in [("City Star", 13.90), ("Moon Bike", 5.00)]:
    changed = change_price(name, price)
    if changed:
        print(f"{name}: {changed} row(s) changed.")
    else:
        print(f"{name}: No price changed; the bike may "
              "not exist or already has that price.")
