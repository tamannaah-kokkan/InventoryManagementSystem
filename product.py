
class Product:
    def __init__(self, product_name, category, price,
                 quantity, min_stock, supplier):

        self.product_name = product_name
        self.category = category
        self.price = price
        self.quantity = quantity
        self.min_stock = min_stock
        self.supplier = supplier

    def display_details(self):
        print("\n----- PRODUCT DETAILS -----")
        print("Product Name:", self.product_name)
        print("Category:", self.category)
        print("Price:", self.price)
        print("Quantity:", self.quantity)
        print("Minimum Stock:", self.min_stock)
        print("Supplier:", self.supplier)

    def is_low_stock(self):
        return self.quantity <= self.min_stock
