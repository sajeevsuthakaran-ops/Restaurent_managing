class Order:
    """This class manages customer orders."""

    def __init__(self, customer):
        """Initialize a new customer order."""
        self.customer = customer
        self.items = []

    def add_order_item(self, name, price):
        """Add a food item to the customers order"""

        if not name.strip():
            print("Food name cannot be empty")
            return

        if price <= 0:
            print("Price cannot be negative or zero")
            return

        item = {"name": name, "price": price}
        self.items.append(item)
        print("Item added successfully to the order")

    def display_order(self):
        """Display all items in the customer order"""
        print("\n CUSTOMER ORDER")

        if len(self.items) == 0:
            print("Order is empty")
        else:
            for item in self.items:
                print(item["name"], "_", item["price"])     

    def calculate_total(self):
        """calculate the total price of the order."""
        total = 0
        for item in self.items:
            total += item["price"]

        return total

    def remove_order_item(self, name):
        """Remove a food item from the customers order."""
        for item in self.items:
            if item["name"].lower() == name.lower():
                self.items.remove(item)
                print("Item removed successfully")
                return

        print("Item not found in the order")            
                