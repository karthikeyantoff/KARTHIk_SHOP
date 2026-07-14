import os
import django

# Configure Django settings environment
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "core.settings")
django.setup()

from shop.models import Product

# Seed data for high-quality retail products with distinct ratings and reviews
products = [
    {
        "name": "UltraFit Smart Watch X",
        "description": "Stay fit and connected with the UltraFit Smart Watch. Features a high-resolution AMOLED display, continuous heart rate monitor, multi-sport tracking, sleep analytics, and an exceptional 10-day battery life. Designed with a sleek aluminum casing and comfortable silicone strap.",
        "price": 149.99,
        "image_url": "https://images.unsplash.com/photo-1542496658-e33a6d0d50f6?auto=format&fit=crop&q=80&w=600",
        "rating": 4.2,
        "num_reviews": 158
    },
    {
        "name": "AcousticNoise Pro Headphones",
        "description": "Experience audio perfection with advanced hybrid Active Noise Cancellation (ANC). Features 40mm custom-tuned drivers, plush memory foam earcups for all-day comfort, Bluetooth 5.2 connectivity, and up to 30 hours of continuous wireless playback with quick-charge capabilities.",
        "price": 299.99,
        "image_url": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&q=80&w=600",
        "rating": 4.7,
        "num_reviews": 245
    },
    {
        "name": "Titanium SuperPhone 15 Pro",
        "description": "Engineered with aerospace-grade titanium, the Titanium SuperPhone 15 Pro features a groundbreaking A17 mobile chip, a pro-tier camera system with a 48MP main lens, dynamic action button, and a stunning Super Retina XDR display with ProMotion technology.",
        "price": 999.99,
        "image_url": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&q=80&w=600",
        "rating": 4.8,
        "num_reviews": 812
    },
    {
        "name": "SwiftBook Air M3 Laptop",
        "description": "Strikingly thin and fast, the SwiftBook Air M3 delivers cutting-edge performance with its next-generation processor. Designed for portability and power, it features an aluminum enclosure, a gorgeous Liquid Retina display, up to 18 hours of battery life, and a fanless silent design.",
        "price": 1199.99,
        "image_url": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?auto=format&fit=crop&q=80&w=600",
        "rating": 4.5,
        "num_reviews": 98
    },
    {
        "name": "CinemaView 55\" 4K Smart TV",
        "description": "Transform your living room with ultra-vivid colors and crisp contrasts. Featuring HDR10+ support, Dolby Atmos sound integration, a bezel-less slim profile, and a built-in smart dashboard to stream your favorite movies and shows from Netflix, Prime Video, and Disney+.",
        "price": 449.99,
        "image_url": "https://images.unsplash.com/photo-1593305841991-05c297ba4575?auto=format&fit=crop&q=80&w=600",
        "rating": 4.4,
        "num_reviews": 64
    }
]

from django.contrib.auth.models import User

print("Starting database seeding...")
for p in products:
    # Use update_or_create to apply updates to existing records
    obj, created = Product.objects.update_or_create(
        name=p["name"],
        defaults={
            "description": p["description"],
            "price": p["price"],
            "image_url": p["image_url"],
            "rating": p["rating"],
            "num_reviews": p["num_reviews"]
        }
    )
    if created:
        print(f"Created product: {p['name']}")
    else:
        print(f"Updated product: {p['name']}")

# Create a default superuser for the admin panel
if not User.objects.filter(username="admin").exists():
    User.objects.create_superuser("admin", "admin@example.com", "adminpass")
    print("Created superuser 'admin' with password 'adminpass'")
else:
    print("Superuser 'admin' already exists")

print("Seeding completed successfully!")
