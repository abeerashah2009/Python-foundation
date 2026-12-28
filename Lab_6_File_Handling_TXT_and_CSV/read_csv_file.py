import csv
from datetime import datetime


def read_sales_data(filename="sales_data.csv"):
    sales = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required = {
                "Date", "Product", "Category",
                "Quantity", "Price", "Sales_Rep"
            }

            if not required.issubset(reader.fieldnames or []):
                raise ValueError("CSV is missing required columns")

            for row in reader:
                try:
                    date = datetime.strptime(row["Date"], "%Y-%m-%d")
                    quantity = int(row["Quantity"])
                    price = float(row["Price"])

                    if quantity < 0 or price < 0:
                        raise ValueError("Negative quantity or price")

                    sales.append({
                        "date": date,
                        "product": row["Product"],
                        "category": row["Category"],
                        "quantity": quantity,
                        "price": price,
                        "total": quantity * price,
                        "sales_rep": row["Sales_Rep"]
                    })

                except (ValueError, TypeError, KeyError) as error:
                    print(f"Skipping invalid row: {error}")

    except (FileNotFoundError, OSError, ValueError) as error:
        print(f"Unable to read sales file: {error}")

    return sales


if __name__ == "__main__":
    for sale in read_sales_data():
        print(sale)
