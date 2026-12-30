from db import connect


def give_credit(giver, receiver, amount):
    connection = connect()
    cursor = connection.cursor()

    try:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        cursor.execute(
            "SELECT credit FROM customers WHERE id = %s FOR UPDATE",
            (giver,)
        )
        row = cursor.fetchone()

        if row is None:
            raise ValueError("Giver not found")
        if row[0] is None or row[0] < amount:
            raise ValueError("Not enough credit")

        cursor.execute(
            "UPDATE customers SET credit = credit - %s WHERE id = %s",
            (amount, giver)
        )
        cursor.execute(
            "UPDATE customers SET credit = credit + %s "
            "WHERE id = %s AND credit IS NOT NULL",
            (amount, receiver)
        )
        if cursor.rowcount != 1:
            raise ValueError("Receiver not found or has no credit value")

        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()


def print_credit():
    connection = connect()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT id, credit FROM customers WHERE id IN (1, 2) ORDER BY id"
        )
        for customer_id, credit in cursor.fetchall():
            print(customer_id, credit)
    finally:
        cursor.close()
        connection.close()


print("Before:")
print_credit()
give_credit(1, 2, 20)
print("After:")
print_credit()
