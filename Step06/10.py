items = []

while True:
    item = input("Item (done to stop): ")
    if item.lower() == "done":
        break
    items.append(item)

print(f"You packed {len(items)} items:")
for item in items:
    print(f"- {item}")