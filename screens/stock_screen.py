
import tkinter as tk
from tkinter import ttk, messagebox

from inventory import Inventory
from stock import StockManager


class StockScreen:

    def __init__(self, parent, on_back):
        self.parent = parent
        self.on_back = on_back
        self.show()

    def show(self):
        for widget in self.parent.winfo_children():
            widget.destroy()

        self.parent.grid_columnconfigure(0, weight=1)
        self.parent.grid_rowconfigure(1, weight=1)

        tk.Label(
            self.parent,
            text="Stock Management",
            font=("Arial", 20, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).grid(row=0, column=0, sticky="w", pady=(0, 15))

        # Stock update form
        form = tk.LabelFrame(
            self.parent,
            text=" Update Product Stock ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=20,
            pady=20
        )
        form.grid(row=1, column=0, sticky="new", pady=10)

        tk.Label(
            form,
            text="Product ID:",
            bg="white",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=0, padx=10, pady=10)

        self.product_id = ttk.Entry(form, width=20)
        self.product_id.grid(row=0, column=1, padx=10)

        tk.Label(
            form,
            text="Quantity:",
            bg="white",
            font=("Arial", 10, "bold")
        ).grid(row=0, column=2, padx=10)

        self.quantity = ttk.Entry(form, width=20)
        self.quantity.grid(row=0, column=3, padx=10)

        ttk.Button(
            form,
            text="Add Stock",
            command=self.add_stock
        ).grid(row=1, column=0, padx=10, pady=15)

        ttk.Button(
            form,
            text="Reduce Stock",
            command=self.reduce_stock
        ).grid(row=1, column=1, padx=10, pady=15)

        ttk.Button(
            form,
            text="Low Stock Alerts",
            command=self.show_low_stock
        ).grid(row=1, column=2, padx=10, pady=15)

        ttk.Button(
            form,
            text="Back to Dashboard",
            command=self.on_back
        ).grid(row=1, column=3, padx=10, pady=15)

        # Current stock table
        table_frame = tk.LabelFrame(
            self.parent,
            text=" Current Stock Details ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=12,
            pady=12
        )
        table_frame.grid(row=2, column=0, sticky="nsew", pady=15)

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        self.stock_table = ttk.Treeview(
            table_frame,
            columns=("ID", "Name", "Quantity", "Minimum"),
            show="headings"
        )

        for column in ("ID", "Name", "Quantity", "Minimum"):
            self.stock_table.heading(column, text=column)
            self.stock_table.column(
                column,
                width=150,
                anchor="center"
            )

        self.stock_table.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.stock_table.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.stock_table.configure(yscrollcommand=scrollbar.set)

        self.load_stock()

    def load_stock(self):
        for item in self.stock_table.get_children():
            self.stock_table.delete(item)

        products = Inventory().view_products()

        for product in products:
            self.stock_table.insert(
                "",
                "end",
                values=(
                    product["product_id"],
                    product["product_name"],
                    product["quantity"],
                    product["min_stock"]
                )
            )

    def update_stock(self, operation):
        try:
            product_id = int(self.product_id.get())
            quantity = int(self.quantity.get())

            if product_id <= 0 or quantity <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid Product ID and a positive quantity."
            )
            return

        manager = StockManager()

        if operation == "add":
            success = manager.add_stock(product_id, quantity)
        else:
            success = manager.reduce_stock(product_id, quantity)

        if success:
            messagebox.showinfo(
                "Success",
                "Stock updated successfully!"
            )

            self.product_id.delete(0, tk.END)
            self.quantity.delete(0, tk.END)
            self.load_stock()

        else:
            messagebox.showerror(
                "Error",
                "Unable to update stock. Check the Product ID and available quantity."
            )

    def add_stock(self):
        self.update_stock("add")

    def reduce_stock(self):
        self.update_stock("reduce")

    def show_low_stock(self):
        products = StockManager().low_stock_alert()

        if products:
            details = "\n".join(
                f"{p['product_name']} - Quantity: {p['quantity']}"
                for p in products
            )

            messagebox.showwarning(
                "Low Stock Alert",
                details
            )
        else:
            messagebox.showinfo(
                "Stock Status",
                "All products have sufficient stock."
            )
