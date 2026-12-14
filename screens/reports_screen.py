
import tkinter as tk
from tkinter import ttk, messagebox

from reports import ReportManager


class ReportsScreen:

    def __init__(self, parent, on_back):
        self.parent = parent
        self.on_back = on_back
        self.report_manager = ReportManager()
        self.current_data = []
        self.current_filename = ""

        self.show()

    def show(self):
        for widget in self.parent.winfo_children():
            widget.destroy()

        self.parent.grid_columnconfigure(0, weight=1)
        self.parent.grid_rowconfigure(1, weight=1)

        tk.Label(
            self.parent,
            text="Reports and Analytics",
            font=("Arial", 20, "bold"),
            bg="#f3f5f9",
            fg="#263747"
        ).grid(row=0, column=0, sticky="w", pady=(0, 15))

        # Report selection
        controls = tk.LabelFrame(
            self.parent,
            text=" Select Report ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=15,
            pady=15
        )
        controls.grid(row=1, column=0, sticky="new", pady=10)

        buttons = [
            ("Stock Report", self.show_stock_report),
            ("Sales Report", self.show_sales_report),
            ("Purchase Report", self.show_purchase_report),
            ("Low Stock Report", self.show_low_stock_report)
        ]

        for index, (name, action) in enumerate(buttons):
            ttk.Button(
                controls,
                text=name,
                command=action
            ).grid(row=0, column=index, padx=8, pady=8)

        # Report table
        table_frame = tk.LabelFrame(
            self.parent,
            text=" Report Details ",
            font=("Arial", 11, "bold"),
            bg="white",
            padx=12,
            pady=12
        )
        table_frame.grid(row=2, column=0, sticky="nsew", pady=15)

        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(0, weight=1)

        self.report_table = ttk.Treeview(
            table_frame,
            show="headings"
        )

        self.report_table.grid(
            row=0, column=0, sticky="nsew"
        )

        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.report_table.yview
        )
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.report_table.configure(
            yscrollcommand=scrollbar.set
        )

        # Bottom buttons
        actions = tk.Frame(self.parent, bg="#f3f5f9")
        actions.grid(row=3, column=0, sticky="ew", pady=10)

        ttk.Button(
            actions,
            text="Export to CSV",
            command=self.export_report
        ).pack(side="left", padx=5)

        ttk.Button(
            actions,
            text="Back to Dashboard",
            command=self.on_back
        ).pack(side="right", padx=5)

    def display_report(self, data, filename):
        self.current_data = data
        self.current_filename = filename

        self.report_table.delete(
            *self.report_table.get_children()
        )

        if not data:
            self.report_table["columns"] = ()
            messagebox.showinfo(
                "No Records",
                "No data is available for this report."
            )
            return

        columns = list(data[0].keys())

        self.report_table["columns"] = columns

        for column in columns:
            self.report_table.heading(
                column,
                text=column.replace("_", " ").title()
            )
            self.report_table.column(
                column,
                width=140,
                minwidth=80,
                anchor="center"
            )

        for record in data:
            self.report_table.insert(
                "",
                "end",
                values=[record.get(column) for column in columns]
            )

    def show_stock_report(self):
        data = self.report_manager.stock_report()
        self.display_report(data, "stock_report.csv")

    def show_sales_report(self):
        data = self.report_manager.sales_report()
        self.display_report(data, "sales_report.csv")

    def show_purchase_report(self):
        data = self.report_manager.purchase_report()
        self.display_report(data, "purchase_report.csv")

    def show_low_stock_report(self):
        data = self.report_manager.low_stock_report()
        self.display_report(data, "low_stock_report.csv")

    def export_report(self):
        if not self.current_data:
            messagebox.showwarning(
                "No Data",
                "Select a report containing records before exporting."
            )
            return

        success = self.report_manager.export_to_csv(
            self.current_data,
            self.current_filename
        )

        if success:
            messagebox.showinfo(
                "Export Successful",
                f"Report saved as {self.current_filename}"
            )
