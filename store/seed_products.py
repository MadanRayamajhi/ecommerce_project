from store.models import Product, Category

category, _ = Category.objects.get_or_create(
    slug="electronics",
    defaults={"name": "Electronics"}
)

products = [
    {
        "name": "Wireless Headphones",
        "slug": "wireless-headphones",
        "description": "High-quality wireless headphones.",
        "price": "2500.00",
        "stock": 10,
        "is_active": True,
    },
    {
        "name": "Smart Watch",
        "slug": "smart-watch",
        "description": "Modern smartwatch for everyday use.",
        "price": "4200.00",
        "stock": 15,
        "is_active": True,
    },
    {
        "name": "School Backpack",
        "slug": "school-backpack",
        "description": "Durable backpack for students.",
        "price": "1800.00",
        "stock": 20,
        "is_active": True,
    },
    {
        "name": "Coffee Maker",
        "slug": "coffee-maker",
        "description": "Easy-to-use coffee maker.",
        "price": "3500.00",
        "stock": 8,
        "is_active": True,
    },
]

for item in products:
    Product.objects.update_or_create(
        slug=item["slug"],
        defaults={
            **item,
            "category": category,
        }
    )

print("Products added successfully!")
print("Total active products:", Product.objects.filter(is_active=True).count())