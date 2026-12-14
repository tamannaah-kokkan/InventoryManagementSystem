
import threading
from stock import StockManager


class StockMonitor:

    def __init__(self, root, callback, interval=60):
        self.root = root
        self.callback = callback
        self.interval = interval
        self.stop_event = threading.Event()
        self.thread = None
        self.previous_low_stock_ids = None

    def start(self):
        if self.thread is None:
            self.thread = threading.Thread(
                target=self.monitor_stock,
                daemon=True
            )
            self.thread.start()

    def monitor_stock(self):
        while not self.stop_event.is_set():

            try:
                products = StockManager().low_stock_alert()

                current_ids = tuple(sorted(
                    product["product_id"] for product in products
                ))

                if self.previous_low_stock_ids is None:
                    # First check: remember existing low-stock products silently
                    self.previous_low_stock_ids = current_ids

                elif current_ids != self.previous_low_stock_ids:
                    self.previous_low_stock_ids = current_ids

                    if current_ids:
                        self.root.after(
                            0,
                            lambda data=products: self.callback(data)
                        )

            except Exception as error:
                print("Stock monitoring error:", error)

            self.stop_event.wait(self.interval)

    def stop(self):
        self.stop_event.set()
