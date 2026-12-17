# Restaurant System

A Python object-oriented restaurant system that loads menu items from a text file, takes customer order input, calculates bills, and saves a bill summary.

## Installation and Execution

1. Clone or download the repository to your computer:
git clone https://github.com/marklovescat/B100-PYTHON-PROJECT-RESTAURANT-SYSTEM-2.git

## Example Usage
--- Menu ---
1. Soup - $4.50 (Starter)
2. Salad - $5.50 (Starter)
3. Burger - $9.00 (Main)
4. Pasta - $10.50 (Main)
5. Tea - $2.50 (Drink)
Enter a menu item number to order (or press Enter to finish): 3
Added: Burger
## Key Features and Files
*main.py: Entry point that reads menu.txt, handles missing or invalid data with try/except, prompts for user input, displays the bill, and writes bill_summary.txt.
• menu.txt: Sample menu data formatted as name,price,category.
• restaurant_system/__init__.py: Package initialization file.
• restaurant_system/menu_item.py: Defines the MenuItem class.
• restaurant_system/order.py: Defines the Order class.
• restaurant_system/bill.py: Defines the Bill class.
• restaurant_system/restaurant.py: Defines the Restaurant class.
