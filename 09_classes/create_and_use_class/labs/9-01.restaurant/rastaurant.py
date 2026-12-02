# Import Restaurant class from restaurant.py
from restaurant import Restaurant

# Create a Restautarnt instance
restaurant = Restaurant("Sultan Dine", "Kachi Biryani")

#Print attributes
print(f"Restaurant Name: {restaurant.restaurant_name}")
print(f"Cuisine Type: {restaurant.cuisine_type}")

# Call methods
restaurant.describe_restaurant()
restaurant.open_restaurant()
