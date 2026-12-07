class Customer:
    """This class manages and stores customer information."""
    
    def __init__(self, name, phone):
        """Initialize customer details."""
        self.name = name
        self.phone = phone

    def display_customer_details(self):
        """Display the customer's information."""
        print(f"Customer Name: {self.name}")
        print(f"Phone Number: {self.phone}")

    def update_phone(self, new_phone):
        """Update the customers phone number."""
        self.phone = new_phone
        print("Phone number updated successfully")

    def get_customer_name(self):
        """Return the customers name."""
        return self.name

    def get_customer_phone(self):
        """Return the customers phone number."""
        return self.phone

    def check_customer(self):
        """Checks if customer details are available."""
        if self.name and self.phone:
            print("Customer details are available.") 
            return True
        else:
            print("Customer details are not available.")     
            return False  