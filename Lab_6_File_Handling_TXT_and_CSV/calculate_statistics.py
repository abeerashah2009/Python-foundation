from collections import defaultdict
from read_csv_file import read_sales_data


def calculate_sales_statistics(filename="sales_data.csv"):
    sales = read_sales_data(filename)

    by_rep = defaultdict(float)
    by_product = defaultdict(float)
    quantity_by_rep = defaultdict(int)
    quantity_by_product = defaultdict(int)

    for sale in sales:
        by_rep[sale["sales_rep"]] += sale["total"]
        by_product[sale["product"]] += sale["total"]
        quantity_by_rep[sale["sales_rep"]] += sale["quantity"]
        quantity_by_product[sale["product"]] += sale["quantity"]

    total_sales = sum(sale["total"] for sale in sales)
    total_quantity = sum(sale["quantity"] for sale in sales)

    return {
        "total_records": len(sales),
        "total_sales": round(total_sales, 2),
        "total_quantity": total_quantity,
        "average_transaction": round(total_sales / len(sales), 2) if sales else 0,
        "sales_by_rep": dict(by_rep),
        "sales_by_product": dict(by_product),
        "quantity_by_rep": dict(quantity_by_rep),
        "quantity_by_product": dict(quantity_by_product)
    }


if __name__ == "__main__":
    print(calculate_sales_statistics())
