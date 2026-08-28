cart = {
    "Laptop": {"price": 1200, "qty": 1},
    "Mouse": {"price": 25, "qty": 2}
}

cart["Keyboard"] = {"price": 45, "qty": 1}
cart["Mouse"]["qty"] = 3
del cart["Laptop"]

total = 0
for item, info in cart.items():
    total += info["price"] * info["qty"]

print("Cart:", cart)
print("Total Price:", total)