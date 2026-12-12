#!/usr/bin/env python3

class CashRegister:
    """A simple cash register that tracks items, a total, and a discount."""

    def __init__(self, discount=0):
        self._discount = 0
        self.discount = discount  # goes through the setter below
        self.total = 0
        self.items = []
        self.previous_transactions = []

    @property
    def discount(self):
        return self._discount

    @discount.setter
    def discount(self, value):
        # must be an integer from 0 to 100 inclusive
        if isinstance(value, int) and 0 <= value <= 100:
            self._discount = value
        else:
            print("Not valid discount")

    def add_item(self, item, price, quantity=1):
        """Add an item (quantity times) and record the transaction."""
        self.total += price * quantity
        for _ in range(quantity):
            self.items.append(item)
        self.previous_transactions.append(
            {"item": item, "price": price, "quantity": quantity}
        )

    def apply_discount(self):
        """Take the discount percentage off the total."""
        if not self.discount:
            print("There is no discount to apply.")
            return

        factor = (100 - self.discount) / 100
        self.total = round(self.total * factor, 2)

        # discount the recorded prices too, so voiding subtracts the right amount
        for transaction in self.previous_transactions:
            transaction["price"] *= factor

        # show $800 rather than $800.0, but keep cents when there are any
        if self.total == int(self.total):
            amount = int(self.total)
        else:
            amount = f"{self.total:.2f}"
        print(f"After the discount, the total comes to ${amount}.")

    def void_last_transaction(self):
        """Undo the most recent add_item call."""
        if not self.previous_transactions:
            return
        last = self.previous_transactions.pop()
        # adding 0.0 turns a possible -0.0 into 0.0
        self.total = round(self.total - last["price"] * last["quantity"], 2) + 0.0
        for _ in range(last["quantity"]):
            self.items.pop()