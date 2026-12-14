
from database import create_connection
from mysql.connector import Error


class SalesManager:

    def record_sale(self, product_id, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return False

        connection = create_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Get product price and available quantity
            cursor.execute(
                """
                SELECT price, quantity
                FROM products
                WHERE product_id = %s
                FOR UPDATE
                """,
                (product_id,)
            )

            product = cursor.fetchone()

            if product is None:
                print("Product not found.")
                return False

            price, available_quantity = product

            # Check stock availability
            if available_quantity < quantity:
                print("Insufficient stock!")
                print("Available quantity:", available_quantity)
                return False

            # Calculate total sale amount
            total_amount = float(price) * quantity

            # Reduce product stock
            cursor.execute(
                """
                UPDATE products
                SET quantity = quantity - %s
                WHERE product_id = %s
                """,
                (quantity, product_id)
            )

            # Save sale details
            cursor.execute(
                """
                INSERT INTO sales
                (product_id, quantity, total_amount)
                VALUES (%s, %s, %s)
                """,
                (product_id, quantity, total_amount)
            )

            # Save transaction history
            cursor.execute(
                """
                INSERT INTO transactions
                (product_id, transaction_type, quantity)
                VALUES (%s, 'SALE', %s)
                """,
                (product_id, quantity)
            )

            connection.commit()

            print("\nSale recorded successfully!")
            print("Quantity sold:", quantity)
            print("Price per item:", price)
            print("Total amount: ₹", total_amount)

            return True

        except Error as e:
            connection.rollback()
            print("Error recording sale:", e)
            return False

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # Display sales history
    def view_sales(self):

        connection = create_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    s.sale_id,
                    p.product_name,
                    s.quantity,
                    s.total_amount,
                    s.sale_date
                FROM sales s
                JOIN products p
                ON s.product_id = p.product_id
                ORDER BY s.sale_date DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Error as e:
            print("Error retrieving sales:", e)
            return []

        finally:
            connection.close()


# Testing sales module
if __name__ == "__main__":

    sales = SalesManager()

    print("\n----- SALES MANAGEMENT -----")
    print("1. Record Sale")
    print("2. View Sales History")

    choice = input("Enter choice: ")

    if choice == "1":

        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity sold: "))

        sales.record_sale(product_id, quantity)

    elif choice == "2":

        records = sales.view_sales()

        if records:
            for record in records:
                print(record)
        else:
            print("No sales records found.")

    else:
        print("Invalid choice.")
