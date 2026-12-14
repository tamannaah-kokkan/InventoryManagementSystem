
from database import create_connection
from mysql.connector import Error


class StockManager:

    # Add incoming stock
    def add_stock(self, product_id, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return False

        connection = create_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Check whether the product exists
            cursor.execute(
                "SELECT product_id FROM products WHERE product_id = %s FOR UPDATE",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                print("Product not found.")
                return False

            # Increase stock quantity
            cursor.execute(
                "UPDATE products SET quantity = quantity + %s WHERE product_id = %s",
                (quantity, product_id)
            )

            # Record the stock transaction
            cursor.execute(
                """
                INSERT INTO transactions
                (product_id, transaction_type, quantity)
                VALUES (%s, 'PURCHASE', %s)
                """,
                (product_id, quantity)
            )

            connection.commit()

            print("Stock added successfully!")
            return True

        except Error as e:
            connection.rollback()
            print("Error adding stock:", e)
            return False

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # Reduce outgoing stock
    def reduce_stock(self, product_id, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return False

        connection = create_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Check available stock
            cursor.execute(
                "SELECT quantity FROM products WHERE product_id = %s FOR UPDATE",
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                print("Product not found.")
                return False

            available_quantity = product[0]

            if available_quantity < quantity:
                print("Insufficient stock!")
                print("Available quantity:", available_quantity)
                return False

            # Reduce stock quantity
            cursor.execute(
                "UPDATE products SET quantity = quantity - %s WHERE product_id = %s",
                (quantity, product_id)
            )

            # Record the transaction
            cursor.execute(
                """
                INSERT INTO transactions
                (product_id, transaction_type, quantity)
                VALUES (%s, 'SALE', %s)
                """,
                (product_id, quantity)
            )

            connection.commit()

            print("Stock reduced successfully!")
            return True

        except Error as e:
            connection.rollback()
            print("Error reducing stock:", e)
            return False

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # Display low-stock products
    def low_stock_alert(self):

        connection = create_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT product_id, product_name, quantity, min_stock
                FROM products
                WHERE quantity <= min_stock
            """

            cursor.execute(query)

            products = cursor.fetchall()

            print("\n----- LOW STOCK ALERTS -----")

            if products:
                for product in products:
                    print(product)
            else:
                print("No low-stock products!")

            return products

        except Error as e:
            print("Error checking stock:", e)
            return []

        finally:
            connection.close()


# Testing stock management
if __name__ == "__main__":

    stock = StockManager()

    print("\n1. Add Stock")
    print("2. Reduce Stock")
    print("3. Low Stock Alerts")

    choice = input("Enter choice: ")

    if choice == "1":
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity to add: "))
        stock.add_stock(product_id, quantity)

    elif choice == "2":
        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity to reduce: "))
        stock.reduce_stock(product_id, quantity)

    elif choice == "3":
        stock.low_stock_alert()

    else:
        print("Invalid choice.")
