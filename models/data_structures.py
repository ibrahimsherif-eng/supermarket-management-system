"""
Core data structures - ported directly from the original Data Structures
course project (Super_Market.ipynb) and adapted to work on top of the
SQLite-backed Product records instead of in-memory-only objects.

Reused as-is (same algorithmic behaviour / complexity):
  - CartNode / ShoppingCart  -> singly linked list          (POS cart)
  - Stack                    -> LIFO undo stack             (cart undo)
  - Inventory                -> binary search + merge sort  (search/sort)
  - top_selling / near_expiry-> heapq max-/min-heap         (analytics)
"""
from __future__ import annotations
import heapq


# =====================================================================
#  LINKED LIST -> Shopping Cart  (unchanged from the original project)
# =====================================================================

class CartNode:
    def __init__(self, product, quantity=1):
        self.product = product      # dict-like row with .price / .name / .id
        self.quantity = quantity
        self.next = None


class ShoppingCart:
    """Singly linked list cart. add/remove are O(n); total_price is O(n)."""

    def __init__(self):
        self.head = None

    def add_item(self, product, quantity=1):
        current = self.head
        while current:
            if current.product["id"] == product["id"]:
                current.quantity += quantity
                return
            current = current.next
        node = CartNode(product, quantity)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node

    def remove_item(self, product_id):
        prev, cur = None, self.head
        while cur:
            if cur.product["id"] == product_id:
                if prev:
                    prev.next = cur.next
                else:
                    self.head = cur.next
                return cur
            prev, cur = cur, cur.next
        return None

    def set_quantity(self, product_id, quantity):
        cur = self.head
        while cur:
            if cur.product["id"] == product_id:
                cur.quantity = max(0, quantity)
                if cur.quantity == 0:
                    self.remove_item(product_id)
                return
            cur = cur.next

    def total_price(self):
        total, cur = 0.0, self.head
        while cur:
            total += cur.product["price"] * cur.quantity
            cur = cur.next
        return round(total, 2)

    def item_count(self):
        count, cur = 0, self.head
        while cur:
            count += cur.quantity
            cur = cur.next
        return count

    def is_empty(self):
        return self.head is None

    def as_list(self):
        """Flatten the linked list into a plain Python list for UI tables."""
        items, cur = [], self.head
        while cur:
            items.append({
                "product": cur.product,
                "quantity": cur.quantity,
                "subtotal": round(cur.product["price"] * cur.quantity, 2),
            })
            cur = cur.next
        return items

    def clear(self):
        self.head = None


# =====================================================================
#  STACK -> Undo cart actions   (unchanged from the original project)
# =====================================================================

class Stack:
    def __init__(self, label="Stack"):
        self._data = []
        self.label = label

    def push(self, item):
        self._data.append(item)

    def pop(self):
        return self._data.pop() if self._data else None

    def peek(self):
        return self._data[-1] if self._data else None

    def is_empty(self):
        return len(self._data) == 0

    def size(self):
        return len(self._data)


# =====================================================================
#  BINARY SEARCH + MERGE SORT  (same algorithms as the original project,
#  operating on lists of sqlite3.Row product records)
# =====================================================================

def binary_search_by_name(sorted_products, name):
    """O(log n) search on a list pre-sorted by lowercase name."""
    lo, hi, target = 0, len(sorted_products) - 1, name.lower()
    while lo <= hi:
        mid = (lo + hi) // 2
        key = sorted_products[mid]["name"].lower()
        if key == target:
            return sorted_products[mid]
        elif key < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return None


def merge_sort_by_expiry(products):
    """O(n log n) stable merge sort by expiry_date, returns a new list."""
    products = list(products)
    if len(products) <= 1:
        return products
    mid = len(products) // 2
    left = merge_sort_by_expiry(products[:mid])
    right = merge_sort_by_expiry(products[mid:])
    return _merge(left, right)


def _merge(left, right):
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if (left[i]["expiry_date"] or "") <= (right[j]["expiry_date"] or ""):
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# =====================================================================
#  HEAPS -> Top-selling (max-heap) / Near-expiry (min-heap)
# =====================================================================

def top_selling(products, n=10):
    """O(n + k log n) - heapq.nlargest is a max-heap under the hood."""
    return heapq.nlargest(n, products, key=lambda p: p["sales"])


def nearest_expiry(products, n=10):
    """O(n + k log n) - heapq.nsmallest is a min-heap under the hood."""
    dated = [p for p in products if p["expiry_date"]]
    return heapq.nsmallest(n, dated, key=lambda p: p["expiry_date"])
