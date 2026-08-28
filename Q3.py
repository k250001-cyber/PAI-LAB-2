transactions = ["TX101", "TX102", "TX101", "TX103", "TX104", "TX102", "TX105"]

seen = []
duplicates = []

for tx in transactions:
    if tx in seen:
        if tx not in duplicates:
            duplicates.append(tx)
    else:
        seen.append(tx)

print("Duplicate IDs:", duplicates)
print("Unique IDs:", seen)