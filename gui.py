
from screens.products_screen import ProductsScreen
from screens.stock_screen import StockScreen
from screens.sales_screen import SalesScreen
from screens.purchases_screen import PurchasesScreen
from screens.reports_screen import ReportsScreen
from monitor import StockMonitor
from tkinter import messagebox
import tkinter as tk
from tkinter import ttk

class InventoryApp:

    def __init__(self, root):
        self.root = root
        self.root.title("Inventory and Stock Management System")
        self.root.geometry("1150x720")
        self.root.minsize(850, 600)
        self.root.configure(bg="#f3f5f9")

        # Application header
        header = tk.Frame(root, bg="#263747", height=75)
        header.pack(fill="x")

        tk.Label(
            header,
            text="INVENTORY MANAGEMENT SYSTEM",
            font=("Arial", 19, "bold"),
            bg="#263747",
            fg="white"
        ).pack(side="left", padx=25, pady=20)

        # Main content area
        self.content = tk.Frame(root, bg="#f3f5f9")
        self.content.pack(fill="both", expand=True, padx=25, pady=20)

        self.show_dashboard()

        self.stock_monitor = StockMonitor(
            self.root,
            self.show_low_stock_notification
        )

        self.stock_monitor.start()

        self.root.protocol("WM_DELETE_WINDOW", self.close_application)

    def clear_content(self):
        for widget in self.content.winfo_children():
            widget.destroy()

    def show_dashboard(self):
        self.clear_content()

        # Dashboard heading
        tk.Label(
            self.content,
            text="Dashboard",
            font=("Arial", 24, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).pack(anchor="w", pady=(10, 5))

        tk.Label(
            self.content,
            text="Manage and monitor your inventory operations.",
            font=("Arial", 11),
            bg="#f3f5f9",
            fg="#64748b"
        ).pack(anchor="w", pady=(0, 25))

        # Dashboard cards
        modules = [
            ("01", "Products", "Add, view, search and manage products.",
             self.show_products),

            ("02", "Stock Management", "Monitor stock and manage quantities.",
             self.show_stock),

            ("03", "Sales", "Record sales and view sales history.",
             self.show_sales),

            ("04", "Purchases", "Record purchases and view purchase history.",
             self.show_purchases),

            ("05", "Reports", "View inventory reports and export CSV files.",
             self.show_reports),

            ("06", "Exit Application", "Close the inventory management system.",
             self.close_application)
        ]

        # Responsive card grid
        card_container = tk.Frame(self.content, bg="#f3f5f9")
        card_container.pack(fill="both", expand=True)

        for column in range(3):
            card_container.grid_columnconfigure(column, weight=1)

        for row in range(2):
            card_container.grid_rowconfigure(row, weight=1)

        for index, (number, title, description, action) in enumerate(modules):
            row = index // 3
            column = index % 3

            card = tk.Frame(
                card_container,
                bg="white",
                highlightbackground="#dce3eb",
                highlightthickness=1
            )

            card.grid(
                row=row,
                column=column,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            tk.Label(
                card,
                text=number,
                font=("Arial", 12, "bold"),
                bg="white",
                fg="#2563eb"
            ).pack(anchor="w", padx=20, pady=(18, 8))

            tk.Label(
                card,
                text=title,
                font=("Arial", 15, "bold"),
                bg="white",
                fg="#263747"
            ).pack(anchor="w", padx=20, pady=5)

            tk.Label(
                card,
                text=description,
                font=("Arial", 10),
                bg="white",
                fg="#64748b",
                wraplength=230,
                justify="left"
            ).pack(anchor="w", padx=20, pady=8)

            ttk.Button(
                card,
                text="Open Module",
                command=action
            ).pack(anchor="w", padx=20, pady=(5, 18))

    def show_products(self):
        ProductsScreen(self.content, self.show_dashboard)

    def show_stock(self):
        StockScreen(self.content, self.show_dashboard)

    def show_sales(self):
        SalesScreen(self.content, self.show_dashboard)

    def show_purchases(self):
        PurchasesScreen(self.content, self.show_dashboard)

    def show_reports(self):
        ReportsScreen(self.content, self.show_dashboard)

    def show_low_stock_notification(self, products):
        product_names = "\n".join(
            product["product_name"] for product in products
        )

        messagebox.showwarning(
            "Low Stock Alert",
            "The following products have low stock:\n\n" + product_names
        )

    def close_application(self):
        self.stock_monitor.stop()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = InventoryApp(root)
    root.mainloop()
