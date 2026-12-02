# Class definition
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, location):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.location = location

    def describe_restaurant(self):
        print(f"{self.restaurant_name.title()} serves {self.cuisine_type.title()} at {self.location.title()} branch.")

    def open_restaurant(self):
        print(f"{self.restaurant_name.title()} is now open!")
