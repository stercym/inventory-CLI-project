from models import SessionLocal, Category, Supplier, Product, init_db

def seed():
    init_db()
    session = SessionLocal()

    # Add categories
    beverages = Category(name="Beverages")
    snacks = Category(name="Snacks")

    # Add suppliers
    coca_cola = Supplier(name="Coca Cola Ltd", contact="info@coke.com")
    lays = Supplier(name="Lays", contact="info@lays.com")

    session.add_all([beverages, snacks, coca_cola, lays])
    session.commit()

    # Add products
    coke = Product(name="Coca Cola", price=50.0, stock=100, category=beverages, supplier=coca_cola)
    chips = Product(name="Potato Chips", price=30.0, stock=200, category=snacks, supplier=lays)

    session.add_all([coke, chips])
    session.commit()
    session.close()
    print("Database seeded successfully!")

if __name__ == "__main__":
    seed()
