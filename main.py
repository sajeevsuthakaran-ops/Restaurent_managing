from menu import Menu
from order import Order
from bill import Bill
from customer import Customer


def main():
    """Run the restaurant management system."""

    # Create the food menu
    menu = Menu()

    menu.load_menu() # Load menu from a json file if available
    if len(menu.items) == 0:
      menu.add_item("Pizza", 20)
      menu.add_item("Burger", 10)
      menu.add_item("Pasta", 25)
      menu.add_item("Salad", 15)
      menu.add_item("Soft Drink", 5)

      menu.save_menu()  #Saves the menu to a json file

    # Get customer details
    print("\nWELCOME TO OUR RESTAURANT")

    try:
        name = input("Enter customer name: ")
        phone = input("Enter phone number: ")

        if not name.strip() or not phone.strip():
          raise ValueError("Customer details cannot be empty.")

    except ValueError as error:
        print("Error:", error)
        return

    customer = Customer(name, phone)

    if not customer.check_customer():
        print("Invalid customer details.")
        return

    customer.display_customer_details()

    # Create customer order
    order = Order(customer.get_customer_name())

    # Main interactive menu
    while True:
        print("\n===== RESTAURANT MENU =====")
        print("1. View food menu")
        print("2. Add food to order")
        print("3. Remove food from order")
        print("4. View current order")
        print("5. Generate bill")
        print("6. Exit")

        try:    
            choice = input("Enter your choice: ")
            if choice not in ["1", "2", "3", "4", "5", "6"]:
                print("Invalid choice, Please enter a number from 1 to 6")
                continue

        except ValueError:
            print("Invalid input, Please try again")    
            continue

        if choice == "1":
            menu.display_menu()

            input("\nPress Enter to continue....")

        elif choice == "2":
            menu.display_menu()
            food_name = input("Enter food name: ")

            item = menu.find_item(food_name)

            if item:
                order.add_order_item(
                    item["name"],
                    item["price"]
                )
            else:
                print("Food item not found.")
                input("\nPress Enter to continue....")

        elif choice == "3":
            food_name = input("Enter food name to remove: ")
            order.remove_order_item(food_name)
            input("\nPress Enter to continue....")
            
        elif choice == "4":
            order.display_order()
            print("Order total:", order.calculate_total())
            input("\nPress Enter to continue....")

        elif choice == "5":
            bill = Bill(order)

            tax = order.calculate_total() * 0.15
            bill.set_tax(tax)

            bill.display_bill()
            input("\nPress Enter to continue....")

        elif choice == "6":
            print("Thank you for visiting our restaurant!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()

