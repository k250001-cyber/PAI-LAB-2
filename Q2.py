products = {
    "P101": {"name": "Laptop", "price": 1200, "stock": 10},
    "P102": {"name": "Mouse", "price": 25, "stock": 0},
    "P103": {"name": "Keyboard", "price": 45, "stock": 5}
}

print("Lookup P101:", products["P101"])

products["P101"]["price"] = 1150
products["P103"]["stock"] = 0

out_of_stock = []
for p_id, info in products.items():
    if info["stock"] == 0:
        out_of_stock.append(info["name"])

print("Out of stock:", out_of_stock)