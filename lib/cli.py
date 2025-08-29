from db.session import SessionLocal
from db.models import User, Product, Order


class CLI:
    def __init__(self):
        self.session = SessionLocal()

    def show_menu(self):
        print("\n=== Welcome to the Order Management CLI ===")
        print("Please select an option:")
        print("1. List all users and their orders")
        print("2. Add a new user")
        print("3. Add a new product")
        print("4. Create a new order")
        print("5. Edit a product")
        print("6. Search for a product")
        print("7. Delete a product")
        print("8. Exit")

    def list_user_orders(self):
        users = self.session.query(User).all()
        if not users:
            print("\nNo users found in the database.")
            return

        for user in users:
            print(f"\nUser {user.id}: {user.name} ({user.email})")
            if user.orders:
                for order in user.orders:
                    print(f"  - Order {order.id}: {order.product.name} (KES{order.product.price})")
            else:
                print("  - No orders yet.")

    def add_user(self):
        print("\n=== Add a New User ===")
        name = input("Enter user name: ").strip()
        email = input("Enter user email: ").strip()

        if not name or not email:
            print("Invalid input. Both name and email are required.")
            return

        new_user = User(name=name, email=email)
        self.session.add(new_user)
        self.session.commit()
        print(f"User '{name}' added successfully!")

    def add_product(self):
        print("\n=== Add a New Product ===")
        name = input("Enter product name: ").strip()
        price_input = input("Enter product price: ").strip()
        stock_input = input("Enter opening stock: ").strip()

        try:
            price = float(price_input)            
            if price <= 0:
                raise ValueError
        except ValueError:
            print("Invalid price. Must be a positive number.")
            return
        try:
            stock = int(stock_input)
            if stock <= 0:
                raise ValueError
        except ValueError:
            print("Invalid stock. Must be a positive number.")
            return

        new_product = Product(name=name, price=price, stock=stock)
        self.session.add(new_product)
        self.session.commit()
        print(f"Product '{name}' (KES{price}) added successfully!")

    def create_order(self):
        print("\n=== Create a New Order ===")
        users = self.session.query(User).all()
        products = self.session.query(Product).all()

        if not users or not products:
            print("You need at least one user and one product to create an order.")
            return

        # Show users
        print("\nAvailable Users:")
        for user in users:
            print(f"{user.id}. {user.name} ({user.email})")

        try:
            user_id = int(input("Enter User ID: ").strip())
            user = self.session.query(User).get(user_id)
            if not user:
                raise ValueError
        except ValueError:
            print("Invalid User ID.")
            return

        # Show products
        print("\nAvailable Products:")
        for product in products:
            print(f"{product.id}. {product.name} (KES{product.price})")

        try:
            product_id = int(input("Enter Product ID: ").strip())
            product = self.session.query(Product).get(product_id)
            if not product:
                raise ValueError
        except ValueError:
            print("Invalid Product ID.")
            return

        new_order = Order(user=user, product=product)
        self.session.add(new_order)
        self.session.commit()
        print(f"Order created: {user.name} ordered {product.name} (KES{product.price})")

    def edit_product(self):
        print("\n=== Edit a Product ===")
        products = self.session.query(Product).all()
        if not products:
            print("No products available to edit.")
            return
        for product in products:
            print(f"{product.id}. {product.name} (KES{product.price}) - Stock: {product.stock}")
        try:
            product_id = int(input("Enter Product ID to edit: ").strip())
            product = self.session.query(Product).get(product_id)
            if not product:
                raise ValueError
        except ValueError:
            print("Invalid Product ID.")
            return

        new_name = input(f"Enter new name [{product.name}]: ").strip() or product.name
        new_price_input = input(f"Enter new price [{product.price}]: ").strip()
        new_stock_input = input(f"Enter new stock [{product.stock}]: ").strip()

        try:
            new_price = float(new_price_input) if new_price_input else product.price
            if new_price <= 0:
                raise ValueError
        except ValueError:
            print("Invalid price. Must be a positive number.")
            return
        try:
            new_stock = int(new_stock_input) if new_stock_input else product.stock
            if new_stock < 0:
                raise ValueError
        except ValueError:
            print("Invalid stock. Must be a non-negative integer.")
            return

        product.name = new_name
        product.price = new_price
        product.stock = new_stock
        self.session.commit()
        print(f"Product '{product.name}' updated successfully!")

    def search_product(self):
        print("\n=== Search for a Product ===")
        search_term = input("Enter product name to search: ").strip()
        products = self.session.query(Product).filter(Product.name.ilike(f"%{search_term}%")).all()
        if not products:
            print("No products found matching your search.")
            return
        print("Search Results:")
        for product in products:
            print(f"{product.id}. {product.name} (KES{product.price}) - Stock: {product.stock}")

    def delete_product(self):
        print("\n=== Delete a Product ===")
        products = self.session.query(Product).all()
        if not products:
            print("No products available to delete.")
            return
        for product in products:
            print(f"{product.id}. {product.name} (KES{product.price}) - Stock: {product.stock}")
        try:
            product_id = int(input("Enter Product ID to delete: ").strip())
            product = self.session.query(Product).get(product_id)
            if not product:
                raise ValueError
        except ValueError:
            print("Invalid Product ID.")
            return

        confirm = input(f"Are you sure you want to delete '{product.name}'? (y/n): ").strip().lower()
        if confirm == "y":
            self.session.delete(product)
            self.session.commit()
            print(f"Product '{product.name}' deleted successfully!")
        else:
            print("Delete cancelled.")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.list_user_orders()
            elif choice == "2":
                self.add_user()
            elif choice == "3":
                self.add_product()
            elif choice == "4":
                self.create_order()
            elif choice == "5":
                self.edit_product()
            elif choice == "6":
                self.search_product()
            elif choice == "7":
                self.delete_product()
            elif choice == "8":
                print("Exiting CLI. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number from 1 to 5.")


if __name__ == "__main__":
    cli = CLI()
    cli.run()
