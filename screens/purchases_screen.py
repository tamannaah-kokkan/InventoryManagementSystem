
import tkinter as tk
from tkinter import ttk, messagebox

from inventory import Inventory
from purchases import PurchaseManager


class PurchasesScreen:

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
            text="Purchase Management",
            font=("Arial", 20, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).grid(row=0, column=0, sticky="w", pady=(0, 15))

        # Purchase entry form
        form = tk.LabelFrame(
            self.parent,
            text=" Record New Purchase ",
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
            text="Record Purchase",
            command=self.record_purchase
        ).grid(row=1, column=0, padx=10, pady=15)

        ttk.Button(
            form,
            text="Refresh History",
            command=self.load_purchases
        ).grid(row=1, column=1, padx=10, pady=15)

        ttk.Button(
            form,
            text="Back to Dashboard",
            command=self.on_back
        ).grid(row=1, column=2, padx=10, pady=15)

        # Purchase history table
        table_frame = tk.LabelFrame(
            self.parent,
            text=" Purchase History ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=12,
            pady=12
        )
        table_frame.grid(row=2, column=0, sticky="nsew", pady=15)

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        columns = (
            "Purchase ID", "Product",
            "Quantity", "Total Amount", "Date"
        )

        self.purchase_table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        for column in columns:
            self.purchase_table.heading(column, text=column)
            self.purchase_table.column(
                column,
                width=150,
                anchor="center"
            )

        self.purchase_table.grid(row=0, column=0, sticky="nsew")

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.purchase_table.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.purchase_table.configure(
            yscrollcommand=scrollbar.set
        )

        self.load_purchases()

    def record_purchase(self):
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

        success = PurchaseManager().record_purchase(
            product_id, quantity
        )

        if success:
            messagebox.showinfo(
                "Success",
                "Purchase recorded successfully!"
            )

            self.product_id.delete(0, tk.END)
            self.quantity.delete(0, tk.END)
            self.load_purchases()

        else:
            messagebox.showerror(
                "Error",
                "Purchase could not be recorded. Check the Product ID."
            )

    def load_purchases(self):
        for item in self.purchase_table.get_children():
            self.purchase_table.delete(item)

        purchases = PurchaseManager().view_purchases()

        for purchase in purchases:
            self.purchase_table.insert(
                "",
                "end",
                values=(
                    purchase["purchase_id"],
                    purchase["product_name"],
                    purchase["quantity"],
                    purchase["total_amount"],
                    purchase["purchase_date"]
                )
            )
