
import csv
from inventory import Inventory
from sales import SalesManager
from purchases import PurchaseManager


class ReportManager:

    def stock_report(self):
        inventory = Inventory()
        return inventory.view_products()

    def sales_report(self):
        sales = SalesManager()
        return sales.view_sales()

    def purchase_report(self):
        purchases = PurchaseManager()
        return purchases.view_purchases()

    def low_stock_report(self):
        inventory = Inventory()
        products = inventory.view_products()

        low_stock = []

        for product in products:
            if product["quantity"] <= product["min_stock"]:
                low_stock.append(product)

        return low_stock

    def export_to_csv(self, data, filename):
        if not data:
            print("No data available to export.")
            return False

        try:
            with open(filename, "w", newline="", encoding="utf-8") as file:
                writer = csv.DictWriter(
                    file,
                    fieldnames=data[0].keys()
                )

                writer.writeheader()
                writer.writerows(data)

            print("Report exported successfully:", filename)
            return True

        except (OSError, csv.Error) as error:
            print("Error exporting report:", error)
            return False


if __name__ == "__main__":
    report = ReportManager()

    print("1. Stock Report")
    print("2. Sales Report")
    print("3. Purchase Report")
    print("4. Low Stock Report")

    choice = input("Enter your choice: ")

    if choice == "1":
        data = report.stock_report()
        filename = "stock_report.csv"

    elif choice == "2":
        data = report.sales_report()
        filename = "sales_report.csv"

    elif choice == "3":
        data = report.purchase_report()
        filename = "purchase_report.csv"

    elif choice == "4":
        data = report.low_stock_report()
        filename = "low_stock_report.csv"

    else:
        print("Invalid choice.")
        exit()

    for item in data:
        print(item)

    report.export_to_csv(data, filename)
