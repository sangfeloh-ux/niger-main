import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'airtel_project.settings')
django.setup()

from withdraw.models import StarlinkPackage

# Define the target prices for Niger (XOF - Franc CFA)
# Offers: 750, 1500, 3000, 5500, 12000, 20000 XOF
price_updates = [
    {
        "name": "Forfait Starter",
        "price": 750.00,
        "data_limit": "5 Go",
        "description": "Forfait de démarrage idéal pour un usage léger."
    },
    {
        "name": "Forfait Basique",
        "price": 1500.00,
        "data_limit": "15 Go",
        "description": "Forfait basique pour la navigation quotidienne."
    },
    {
        "name": "Forfait Standard",
        "price": 3000.00,
        "data_limit": "30 Go",
        "description": "Forfait standard pour les familles et le streaming."
    },
    {
        "name": "Forfait Premium",
        "price": 5500.00,
        "data_limit": "60 Go",
        "description": "Forfait premium pour une utilisation intensive."
    },
    {
        "name": "Forfait Business",
        "price": 12000.00,
        "data_limit": "150 Go",
        "description": "Forfait professionnel pour les entreprises."
    },
    {
        "name": "Forfait Illimité",
        "price": 20000.00,
        "data_limit": "Illimité",
        "description": "Accès illimité à internet haut débit Starlink."
    },
]

# First, deactivate all existing packages
StarlinkPackage.objects.all().update(is_active=False)

for pkg in price_updates:
    package, created = StarlinkPackage.objects.update_or_create(
        name=pkg["name"],
        defaults={
            'price': pkg["price"],
            'data_limit': pkg["data_limit"],
            'description': pkg["description"],
            'is_active': True
        }
    )
    if created:
        print(f"Created: {pkg['name']} - XOF {pkg['price']}")
    else:
        print(f"Updated: {pkg['name']} - XOF {pkg['price']}")

print("\nAll Niger packages updated successfully.")
print("Offers: 750, 1500, 3000, 5500, 12000, 20000 XOF")
