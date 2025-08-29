from db.models import SessionLocal, Product

session = SessionLocal()

print("All products in DB:")
for p in session.query(Product).all():
    print(p.id, p.name, p.price, p.stock)
