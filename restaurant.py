from .order import Order

class Restaurant:

    def __init__(self, name):
        self.name = name
        self.menu = []
        self.orders = []
        self.next_order_id = 1

    def __str__(self):
       
        return (
            "Restaurant: " + self.name
            + " | Menu items: " + str(len(self.menu))
            + " | Orders: " + str(len(self.orders))
        )

    def add_menu_item(self, menu_item):
      
        self.menu.append(menu_item)

    def find_menu_item(self, item_name):

        for item in self.menu:
            if item.name == item_name:
                return item
        return None

    def create_order(self, table_number):

        order = Order(self.next_order_id, table_number)
        self.next_order_id = self.next_order_id + 1
        self.orders.append(order)
        return order

