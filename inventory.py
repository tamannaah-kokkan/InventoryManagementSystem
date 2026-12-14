
from database import create_connection
from mysql.connector import Error


class Inventory:

    # 1. Add a new product
    def add_product(self, product):
        connection = create_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                INSERT INTO products
                (product_name, category, price, quantity, min_stock, supplier)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                product.product_name,
                product.category,
                product.price,
                product.quantity,
                product.min_stock,
                product.supplier
            )

            cursor.execute(query, values)
            connection.commit()

            print("Product added successfully!")
            return True

        except Error as e:
            print("Error adding product:", e)
            connection.rollback()
            return False

        finally:
            connection.close()

    # 2. View all products
    def view_products(self):
        connection = create_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)

            query = "SELECT * FROM products ORDER BY product_id"
            cursor.execute(query)

            products = cursor.fetchall()
            return products

        except Error as e:
            print("Error viewing products:", e)
            return []

        finally:
            connection.close()

    # 3. Search for a product
    def search_product(self, keyword):
        connection = create_connection()

        if connection is None:
            return []

        try:
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT * FROM products
                WHERE product_name LIKE %s
                OR category LIKE %s
            """

            search_value = "%" + keyword + "%"
            cursor.execute(query, (search_value, search_value))

            return cursor.fetchall()

        except Error as e:
            print("Error searching product:", e)
            return []

        finally:
            connection.close()

    # 4. Update product details
    def update_product(self, product_id, product):
        connection = create_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = """
                UPDATE products
                SET product_name = %s,
                    category = %s,
                    price = %s,
                    quantity = %s,
                    min_stock = %s,
                    supplier = %s
                WHERE product_id = %s
            """

            values = (
                product.product_name,
                product.category,
                product.price,
                product.quantity,
                product.min_stock,
                product.supplier,
                product_id
            )

            cursor.execute(query, values)
            connection.commit()

            if cursor.rowcount > 0:
                print("Product updated successfully!")
                return True

            print("Product not found or no changes made.")
            return False

        except Error as e:
            print("Error updating product:", e)
            connection.rollback()
            return False

        finally:
            connection.close()

    # 5. Delete a product
    def delete_product(self, product_id):
        connection = create_connection()

        if connection is None:
            return False

        try:
            cursor = connection.cursor()

            query = "DELETE FROM products WHERE product_id = %s"
            cursor.execute(query, (product_id,))

            if cursor.rowcount > 0:
                connection.commit()
                print("Product deleted successfully!")
                return True

            print("Product not found.")
            return False

        except Error as e:
            print("Error deleting product:", e)
            connection.rollback()
            return False

        finally:
            connection.close()


# Testing the inventory module
if __name__ == "__main__":

    inventory = Inventory()

    products = inventory.view_products()

    print("\n----- INVENTORY LIST -----")

    if products:
        for product in products:
            print(product)
    else:
        print("No products found.")
