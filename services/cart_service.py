from __future__ import annotations
from models.data_structures import ShoppingCart, Stack


class CartSession:
    """
    One shopping session (POS lane or a logged-in customer).
    Wraps the original linked-list ShoppingCart + LIFO undo Stack.
    """

    def __init__(self, owner_label="Cart"):
        self.cart = ShoppingCart()
        self.undo_stack = Stack(owner_label + " Undo")

    def add(self, product_row, quantity=1):
        product = dict(product_row)
        self.cart.add_item(product, quantity)
        self.undo_stack.push(("remove", product, quantity))

    def remove(self, product_id):
        node = self.cart.remove_item(product_id)
        if node:
            self.undo_stack.push(("add", node.product, node.quantity))
        return node

    def set_quantity(self, product_id, quantity):
        self.cart.set_quantity(product_id, quantity)

    def undo(self):
        action = self.undo_stack.pop()
        if not action:
            return
        op, product, quantity = action
        if op == "remove":
            self.cart.remove_item(product["id"])
        elif op == "add":
            self.cart.add_item(product, quantity)

    def items(self):
        return self.cart.as_list()

    def total(self):
        return self.cart.total_price()

    def count(self):
        return self.cart.item_count()

    def clear(self):
        self.cart.clear()
        while not self.undo_stack.is_empty():
            self.undo_stack.pop()
