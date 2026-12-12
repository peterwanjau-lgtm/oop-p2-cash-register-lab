# Cash Register

A `CashRegister` class that tracks items and a total.

- `add_item(item, price, quantity)` adds to the total and records the transaction.
- `apply_discount()` takes the discount percentage off the total.
- `void_last_transaction()` undoes the most recent `add_item`.
- `discount` must be an integer from 0 to 100.

![Screenshot](screenshot.png)