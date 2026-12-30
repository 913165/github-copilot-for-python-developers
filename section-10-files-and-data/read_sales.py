import csv


def read_sales(file_name):
    good_rows = []
    bad_rows = []

    with open(file_name, newline="") as file:
        rows = csv.reader(file)
        next(rows, None)

        for line_number, row in enumerate(rows, start=2):
            try:
                count = int(row[2])
                price = float(row[3])
                if count <= 0:
                    raise ValueError
                good_rows.append([row[0], row[1], count, price])
            except ValueError:
                bad_rows.append((line_number, row))

    return good_rows, bad_rows
