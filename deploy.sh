#!/bin/bash

echo "Starting deployment initialization..."

# Ensure migrations are created for the app
echo "Creating migrations..."
python manage.py makemigrations withdraw --noinput

# Run migrations
echo "Applying migrations..."
python manage.py migrate --noinput

# Create superuser
echo "Creating superuser..."
python create_superuser.py

# Update prices/packages in the database
echo "Updating packages and prices..."
python update_prices.py

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput

echo "Initialization complete!"
