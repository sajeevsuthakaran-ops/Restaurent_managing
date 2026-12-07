class Bill:
    """Manages customer bill and calculates the total amount"""

    def __init__(self, order):
        """Initialize the bill with an order and set tax and total to 0."""
        self.order = order
        self.tax = 0
        self.total = 0

    def calculate_total(self):
        """Calculates the total bill amount"""
        self.total = self.order.calculate_total() + self.tax 
        return self.total

    def set_tax(self, tax_amount):
        """Sets the tax amount for the bill"""
        if tax_amount >= 0:
            self.tax = tax_amount
            print("Tax amount updated successfully")
        else:
            print("Tax amount cannot be negative")

    def display_bill(self):
        """Displays the customer's final bill amount"""

        if not self.order.items:
            print("Your order is empty. Please add any food items")
            return
        
        total_amount = self.calculate_total()
        print("\n CUSTOMER BILL")
        print("Order amount:", self.order.calculate_total())
        print("Tax amount:", self.tax)
        print("Total amount:", total_amount)
        print("Thank you for dining with us!")

    def get_bill_summary(self):
        """Returns a summary of the bill including order items, tax, and total amount."""
        summary = {
            "order_items": self.order.items,
            "tax": self.tax,
            "total_amount": self.calculate_total()
        }
        return summary    
                
        