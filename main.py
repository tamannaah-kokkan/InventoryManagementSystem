
from inventory import Inventory
from product import Product


inventory = Inventory()


def add_product():
    print("\n--- ADD NEW PRODUCT ---")

    name = input("Enter product name: ")
    category = input("Enter category: ")
    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))
    min_stock = int(input("Enter minimum stock level: "))
    supplier = input("Enter supplier name: ")

    product = Product(
        name, category, price,
        quantity, min_stock, supplier
    )

    inventory.add_product(product)


def view_products():
    print("\n--- ALL PRODUCTS ---")

    products = inventory.view_products()

    if not products:
        print("No products available.")
        return

    for p in products:
        print("-" * 45)
        print("ID:", p["product_id"])
        print("Name:", p["product_name"])
        print("Category:", p["category"])
        print("Price: ₹", p["price"])
        print("Quantity:", p["quantity"])
        print("Minimum Stock:", p["min_stock"])
        print("Supplier:", p["supplier"])


def search_product():
    keyword = input("\nEnter product name or category: ")

    products = inventory.search_product(keyword)

    if products:
        for p in products:
            print(p)
    else:
        print("No matching products found.")


def update_product():
    product_id = int(input("Enter product ID to update: "))

    name = input("Enter new product name: ")
    category = input("Enter new category: ")
    price = float(input("Enter new price: "))
    quantity = int(input("Enter new quantity: "))
    min_stock = int(input("Enter new minimum stock: "))
    supplier = input("Enter new supplier: ")

    product = Product(
        name, category, price,
        quantity, min_stock, supplier
    )

    inventory.update_product(product_id, product)


def delete_product():
    product_id = int(input("Enter product ID to delete: "))

    confirm = input("Are you sure? (yes/no): ")

    if confirm.lower() == "yes":
        inventory.delete_product(product_id)
    else:
        print("Deletion cancelled.")


while True:

    print("\n================================")
    print(" INVENTORY MANAGEMENT SYSTEM")
    print("================================")
    print("1. Add Product")
    print("2. View Products")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_product()

    elif choice == "2":
        view_products()

    elif choice == "3":
        search_product()

    elif choice == "4":
        update_product()

    elif choice == "5":
        delete_product()

    elif choice == "6":
        print("Thank you for using Inventory Management System!")
        break

    else:
        print("Invalid choice. Please try again.")
