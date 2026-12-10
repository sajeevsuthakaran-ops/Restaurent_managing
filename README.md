Restaurant Management System

1. Project Title and Purpose

My project is a Restaurant Managing System developed using python programming language. The main purpose of this project is to manage the basic restaurant activities that happens daily at a restaurant, like food menus, customer details, orders and bill calculation.

I have created this program to make restaurant management easier and to understand how python can be used to make a system where adding classes and functions can be used to make a real project.


2. Installation and Execution

To run this project, follow these steps:

1. Install Python on your computer.

2. Download or copy the project from GitHub.

3. Open the project folder in Visual Studio Code or any other.

4. Open the terminal in VS Code.

5. Run the following command:
   
   "python main.py"

6. The program will start and ask for customer details.

This project uses the built-in JSON module, so no additional libraries are required.

3. Example Usage

When the program starts, it asks the user to enter the customer name and phone number.

After entering the details, the user can choose from the following options:

1. View food menu
2. Add food to order
3. Remove food from order
4. View current order
5. Generate bill
6. Exit

For example, the customer can select Pizza and Burger from the menu. The program adds the selected items to the order and calculates the total amount. It also adds 15% tax while generating the bill.

4. Key Features

- Display available food items and prices.
- Add and remove food items from the menu.
- Search for food items.
- Save and load menu details using a JSON file.
- Store and display customer details.
- Add and remove items from customer orders.
- Calculate the order total.
- Generate the final bill with 15% tax.
- Display messages for invalid inputs and empty orders.

5. Project Files

The project contains the following files:

- "main.py" – Main program that runs the system.
- "menu.py" – Manages food items and menu details.
- "customer.py" – Stores and manages customer information.
- "order.py" – Manages customer orders and calculates the total.
- "bill.py" – Calculates and displays the final bill.
- "menu.json" – Stores the menu items and their prices.
- "README.md" – Contains information about the project.