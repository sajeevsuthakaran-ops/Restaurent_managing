import json


class Menu:
    """This class manages restaurent food items."""

    def __init__(self):
        """Initialize the menu with an empty list of items."""
        self.items = []

     #method 1: Add food item
    def add_item(self, name, price):
        """Add a new food item to the menu."""
        item = {"name": name, "price": price}

        self.items.append(item)
        print("Item added successfully")

        #method 2: Display all food items
    def display_menu(self):
        """Display all food items in the menu."""
        print("\n RESTAURENT MENU")

        if len(self.items) ==0:
                print("Menu is empty")
        else:
                for item in self.items:
                    print(item["name"], "-", item["price"])

        #method 3: Search for a item
    def find_item(self, name):
        """Search for a food item in the menu."""
        for item in self.items:
                 if item ["name"].lower() == name.lower():
                      return item


        return None

      #method 4: Remove a food item
    def remove_item(self, name):
        """Remove a food item from the menu."""
        for item in self.items:
              if item["name"].lower() == name.lower():

                   self.items.remove(item)
                   print("Item removed successfully")
                   return


        print("item not found in the menu")      


    def save_menu(self):
        """Save menu items to a JSON file."""
        with open("menu.json", "w") as file:
            json.dump(self.items, file, indent=4)

        print("Menu saved successfully.")

    def load_menu(self):
        """Load menu items from a JSON file."""
        try:
            with open("menu.json", "r") as file:
                self.items = json.load(file)

            print("Menu loaded successfully.")

        except FileNotFoundError:
            print("No saved menu found.")

         