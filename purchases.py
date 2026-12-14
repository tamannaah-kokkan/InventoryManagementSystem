
from database import create_connection
from mysql.connector import Error


class PurchaseManager:

    def record_purchase(self, product_id, quantity):

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return False

        connection = create_connection()

        if connection is None:
            return False

        cursor = None

        try:
            cursor = connection.cursor()

            # Get product price
            cursor.execute(
                """
                SELECT price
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

            price = product[0]

            # Calculate purchase amount
            total_amount = float(price) * quantity

            # Increase stock
            cursor.execute(
                """
                UPDATE products
                SET quantity = quantity + %s
                WHERE product_id = %s
                """,
                (quantity, product_id)
            )

            # Save purchase record
            cursor.execute(
                """
                INSERT INTO purchases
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
                VALUES (%s, 'PURCHASE', %s)
                """,
                (product_id, quantity)
            )

            connection.commit()

            print("\nPurchase recorded successfully!")
            print("Quantity purchased:", quantity)
            print("Total amount: ₹", total_amount)

            return True

        except Error as e:
            connection.rollback()
            print("Error recording purchase:", e)
            return False

        finally:
            if cursor:
                cursor.close()
            connection.close()

    # View purchase history
    def view_purchases(self):

        connection = create_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT
                    p.purchase_id,
                    pr.product_name,
                    p.quantity,
                    p.total_amount,
                    p.purchase_date
                FROM purchases p
                JOIN products pr
                ON p.product_id = pr.product_id
                ORDER BY p.purchase_date DESC
            """

            cursor.execute(query)

            return cursor.fetchall()

        except Error as e:
            print("Error retrieving purchases:", e)
            return []

        finally:
            connection.close()


# Testing purchase module
if __name__ == "__main__":

    purchase = PurchaseManager()

    print("\n----- PURCHASE MANAGEMENT -----")
    print("1. Record Purchase")
    print("2. View Purchase History")

    choice = input("Enter choice: ")

    if choice == "1":

        product_id = int(input("Enter product ID: "))
        quantity = int(input("Enter quantity purchased: "))

        purchase.record_purchase(product_id, quantity)

    elif choice == "2":

        records = purchase.view_purchases()

        if records:
            for record in records:
                print(record)
        else:
            print("No purchase records found.")

    else:
        print("Invalid choice.")
