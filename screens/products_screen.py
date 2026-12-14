
import tkinter as tk
from tkinter import ttk, messagebox

from inventory import Inventory
from product import Product


class ProductsScreen:

    def __init__(self, parent, on_back):
        self.parent = parent
        self.on_back = on_back

        self.show()

    def show(self):
        for widget in self.parent.winfo_children():
            widget.destroy()

        self.parent.grid_columnconfigure(0, weight=1)
        self.parent.grid_rowconfigure(2, weight=1)

        tk.Label(
            self.parent,
            text="Product Management",
            font=("Arial", 20, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).grid(row=0, column=0, sticky="w", pady=(0, 15))

        form = tk.LabelFrame(
            self.parent,
            text=" Add New Product ",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#263747",
            padx=15,
            pady=12
        )
        form.grid(row=1, column=0, sticky="ew", pady=(0, 18))

        for col in range(3):
            form.grid_columnconfigure(col, weight=1)

        self.entries = {}

        fields = [
            ("Product Name", "name"),
            ("Category", "category"),
            ("Supplier", "supplier"),
            ("Price", "price"),
            ("Initial Quantity", "quantity"),
            ("Minimum Stock", "min_stock")
        ]

        for index, (label, key) in enumerate(fields):
            row = index // 3
            col = index % 3

            tk.Label(
                form,
                text=label,
                font=("Arial", 10, "bold"),
                bg="white",
                fg="#334155"
            ).grid(row=row * 2, column=col, sticky="w",
                   padx=10, pady=(8, 3))

            entry = ttk.Entry(form, font=("Arial", 11))
            entry.grid(row=row * 2 + 1, column=col,
                       sticky="ew", padx=10, pady=(0, 8))

            self.entries[key] = entry

        actions = tk.Frame(form, bg="white")
        actions.grid(row=4, column=0, columnspan=3,
                     sticky="w", padx=10, pady=8)

        ttk.Button(
            actions,
            text="Save Product",
            command=self.add_product
        ).pack(side="left", padx=(0, 10))

        ttk.Button(
            actions,
            text="Clear Form",
            command=self.clear_form
        ).pack(side="left")

        table_frame = tk.LabelFrame(
            self.parent,
            text=" Product Inventory ",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#263747",
            padx=12,
            pady=12
        )
        table_frame.grid(row=2, column=0, sticky="nsew")

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        columns = (
            "ID", "Name", "Category", "Price",
            "Quantity", "Minimum Stock", "Supplier"
        )

        self.product_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        widths = [55, 160, 110, 90, 90, 115, 150]

        for column, width in zip(columns, widths):
            self.product_table.heading(column, text=column)
            self.product_table.column(
                column,
                width=width,
                minwidth=55,
                anchor="center",
                stretch=True
            )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.product_table.yview
        )

        self.product_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.product_table.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        ttk.Button(
            table_frame,
            text="Refresh Products",
            command=self.load_products
        ).grid(row=1, column=0, sticky="w", pady=(12, 0))

        ttk.Button(
            table_frame,
            text="Back to Dashboard",
            command=self.on_back
        ).grid(row=1, column=1, sticky="e", pady=(12, 0))

        self.load_products()

    def clear_form(self):
        for entry in self.entries.values():
            entry.delete(0, tk.END)

        self.entries["name"].focus()

    def add_product(self):
        name = self.entries["name"].get().strip()
        category = self.entries["category"].get().strip()
        supplier = self.entries["supplier"].get().strip()

        try:
            if not name:
                raise ValueError("Product name is required.")

            price = float(self.entries["price"].get())
            quantity = int(self.entries["quantity"].get())
            min_stock = int(self.entries["min_stock"].get())

            if price <= 0:
                raise ValueError("Price must be greater than zero.")

            if quantity < 0 or min_stock < 0:
                raise ValueError("Quantities cannot be negative.")

        except ValueError as error:
            messagebox.showerror("Invalid Input", str(error))
            return

        product = Product(
            name, category, price,
            quantity, min_stock, supplier
        )

        inventory = Inventory()

        if inventory.add_product(product):
            messagebox.showinfo(
                "Success",
                "Product added successfully!"
            )
            self.clear_form()
            self.load_products()
        else:
            messagebox.showerror(
                "Error",
                "Unable to add product. Check the database connection."
            )

    def load_products(self):
        for item in self.product_table.get_children():
            self.product_table.delete(item)

        products = Inventory().view_products()

        for product in products:
            self.product_table.insert(
                "",
                "end",
                values=(
                    product["product_id"],
                    product["product_name"],
                    product["category"],
                    product["price"],
                    product["quantity"],
                    product["min_stock"],
                    product["supplier"]
                )
            )
