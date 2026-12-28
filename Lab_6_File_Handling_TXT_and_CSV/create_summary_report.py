import csv
from collections import defaultdict
from read_csv_file import read_sales_data


def create_reports(input_file="sales_data.csv"):
    sales = read_sales_data(input_file)

    if not sales:
        print("No sales data available.")
        return False

    summary = defaultdict(list)

    for sale in sales:
        summary[("Representative", sale["sales_rep"])].append(sale)
        summary[("Product", sale["product"])].append(sale)

    try:
        with open("sales_summary.csv", "w", newline="", encoding="utf-8") as file:
            fields = [
                "Type", "Name", "Total_Sales", "Total_Quantity",
                "Num_Transactions", "Avg_Sale_Amount"
            ]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for (kind, name), records in sorted(summary.items()):
                total = sum(item["total"] for item in records)
                quantity = sum(item["quantity"] for item in records)

                writer.writerow({
                    "Type": kind,
                    "Name": name,
                    "Total_Sales": f"{total:.2f}",
                    "Total_Quantity": quantity,
                    "Num_Transactions": len(records),
                    "Avg_Sale_Amount": f"{total / len(records):.2f}"
                })

        with open("detailed_sales_report.csv", "w", newline="", encoding="utf-8") as file:
            fields = [
                "Date", "Product", "Category", "Quantity",
                "Price", "Total_Amount", "Sales_Rep",
                "Month", "Day_of_Week"
            ]
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            for sale in sales:
                date = sale["date"]
                writer.writerow({
                    "Date": date.strftime("%Y-%m-%d"),
                    "Product": sale["product"],
                    "Category": sale["category"],
                    "Quantity": sale["quantity"],
                    "Price": f'{sale["price"]:.2f}',
                    "Total_Amount": f'{sale["total"]:.2f}',
                    "Sales_Rep": sale["sales_rep"],
                    "Month": date.strftime("%B"),
                    "Day_of_Week": date.strftime("%A")
                })

        print("Both reports created successfully.")
        return True

    except OSError as error:
        print(f"Report creation failed: {error}")
        return False


if __name__ == "__main__":
    create_reports()
