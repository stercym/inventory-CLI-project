def stock_summary(products):
    """Return stock summary using list, dict, and tuple"""
    summary = []
    for p in products:
        summary.append({
            "id": p.id,
            "name": p.name,
            "stock": p.stock,
            "price": p.price,
            "category": p.category.name if p.category else None,
            "supplier": p.supplier.name if p.supplier else None
        })
    return summary

def format_product(product):
    """Format a product tuple for CLI output"""
    return (product.id, product.name, product.stock, product.price)
