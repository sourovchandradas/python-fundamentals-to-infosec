# User class definition
class Users:
    def __init__(self, first_name, last_name, age, department, city):

        # Initialize User attributes
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.department = department
        self.city = city
    # Display user informatioin
    def describe_user(self):
        print(f"User: {self.first_name} {self.last_name}")
        print(f"Age: {self.age}")
        print(f"Department: {self.department}")
        print(f"City: {self.city}")

    # Greeting user
    def greet_user(self):
        print(f"Hello, {self.first_name} {self.last_name}!\n")
