
import tkinter as tk
from tkinter import ttk, messagebox

from inventory import Inventory
from sales import SalesManager


class SalesScreen:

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
            text="Sales Management",
            font=("Arial", 20, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).grid(row=0, column=0, sticky="w", pady=(0, 15))

        # Sale entry form
        form = tk.LabelFrame(
            self.parent,
            text=" Record New Sale ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=20,
            pady=20
        )
        form.grid(row=1, column=0, sticky="new", pady=10)

        tk.Label(
            form,
            text="Product ID:",
            bg="white"
        ).grid(row=0, column=0, padx=10, pady=10)

        self.product_id = ttk.Entry(form, width=20)
        self.product_id.grid(row=0, column=1, padx=10)

        tk.Label(
            form,
            text="Quantity:",
            bg="white"
        ).grid(row=0, column=2, padx=10)

        self.quantity = ttk.Entry(form, width=20)
        self.quantity.grid(row=0, column=3, padx=10)

        ttk.Button(
            form,
            text="Record Sale",
            command=self.record_sale
        ).grid(row=1, column=0, padx=10, pady=15)

        ttk.Button(
            form,
            text="Refresh History",
            command=self.load_sales
        ).grid(row=1, column=1, padx=10, pady=15)

        ttk.Button(
            form,
            text="Back to Dashboard",
            command=self.on_back
        ).grid(row=1, column=2, padx=10, pady=15)

        # Sales history table
        table_frame = tk.LabelFrame(
            self.parent,
            text=" Sales History ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=12,
            pady=12
        )
        table_frame.grid(row=2, column=0, sticky="nsew", pady=15)

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        columns = ("Sale ID", "Product", "Quantity", "Total Amount", "Date")

        self.sales_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.sales_table.heading(column, text=column)
            self.sales_table.column(
                column,
                width=150,
                anchor="center"
            )

        self.sales_table.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.sales_table.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.sales_table.configure(yscrollcommand=scrollbar.set)

        self.load_sales()

    def record_sale(self):
        try:
            product_id = int(self.product_id.get())
            quantity = int(self.quantity.get())

            if product_id <= 0 or quantity <= 0:
                raise ValueError

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Enter a valid Product ID and positive quantity."
            )
            return

        success = SalesManager().record_sale(product_id, quantity)

        if success:
            messagebox.showinfo("Success", "Sale recorded successfully!")
            self.product_id.delete(0, tk.END)
            self.quantity.delete(0, tk.END)
            self.load_sales()
        else:
            messagebox.showerror(
                "Error",
                "Sale failed. Check product ID and available stock."
            )

    def load_sales(self):
        for item in self.sales_table.get_children():
            self.sales_table.delete(item)

        sales = SalesManager().view_sales()

        for sale in sales:
            self.sales_table.insert(
                "",
                "end",
                values=(
                    sale["sale_id"],
                    sale["product_name"],
                    sale["quantity"],
                    sale["total_amount"],
                    sale["sale_date"]
                )
            )
