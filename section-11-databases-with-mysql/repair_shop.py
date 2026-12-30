def bring(connection, name, phone, bike, problem):
    phone = phone.replace(" ", "").replace("-", "")
    cursor = connection.cursor()

    try:
        cursor.execute(
            "INSERT INTO owners (name, phone) VALUES (%s, %s) "
            "ON DUPLICATE KEY UPDATE id = LAST_INSERT_ID(id)",
            (name, phone)
        )
        owner_id = cursor.lastrowid

        cursor.execute(
            "INSERT INTO repairs (owner_id, bike, problem) "
            "VALUES (%s, %s, %s)",
            (owner_id, bike, problem)
        )
        repair_id = cursor.lastrowid
        connection.commit()
        return repair_id
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()


def finish(connection, repair_id, price):
    cursor = connection.cursor()

    try:
        cursor.execute(
            "UPDATE repairs SET price = %s, finished = CURDATE() "
            "WHERE id = %s",
            (price, repair_id)
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()


def waiting(connection):
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT repairs.id, owners.name, repairs.bike, "
            "repairs.problem, repairs.brought "
            "FROM repairs JOIN owners ON repairs.owner_id = owners.id "
            "WHERE repairs.finished IS NULL "
            "ORDER BY repairs.brought, repairs.id"
        )
        return cursor.fetchall()
    finally:
        cursor.close()
