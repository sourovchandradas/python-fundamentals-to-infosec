# Restaurant class definition
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):

        # Initialize restaurant attributes
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    # Display restaurant information
    def describe_restaurant(self):
        print(f"{self.restaurant_name} serves {self.cuisine_type}.")

    # Show restaurant status
    def open_restaurant(self):
        print(f"{self.restaurant_name} is now open!")
