"""Define the Bill class for calculating and formatting an order's bill."""


class Bill:
    """Represent a bill generated from an Order."""

    def __init__(self, order, tax_rate=0.0):
        """Initialize a bill from an order and an optional tax rate."""
        if order is None:
            raise ValueError("Order cannot be None.")
        if tax_rate < 0:
            raise ValueError("Tax rate cannot be negative.")
        self.order = order
        self.tax_rate = tax_rate

    def calculate_subtotal(self):
        """Calculate the total price of items in the order before tax."""
        subtotal = 0.0
        for item in self.order.items:
            subtotal = subtotal + item.price
        return subtotal

    def calculate_tax(self):
        """Calculate the tax amount for the order."""
        return self.calculate_subtotal() * self.tax_rate

    def calculate_total(self):
        """Calculate the final bill total including tax."""
        return self.calculate_subtotal() + self.calculate_tax()

    def __str__(self):
        """Return a readable summary of the bill."""
        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax()
        total = self.calculate_total()
        return (
            f"Bill for Order #{self.order.order_id} (Table {self.order.table_number})\n"
            f"Subtotal: ${subtotal:.2f}\n"
            f"Tax: ${tax:.2f}\n"
            f"Total: ${total:.2f}"
        )

