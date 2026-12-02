import csv
import json

#simple dogonline inventory to csv script

with open("inventory.json", encoding="utf-8") as file:
    data = json.load(file)

inventory = data[1]["result"]["data"]["json"]["inventory"]
# for item in inventory:
#     print(f" {item['name']}")
#     print(f" {item['price']}")
#     print(f" {item['description']}")
with open("inventory.csv", "w", newline="", encoding="utf-8") as inv:
    headers= ['id','name', 'price', 'description','categories']
    write= csv.DictWriter(inv, fieldnames=headers, extrasaction='ignore')
    write.writeheader()
    write.writerows(inventory)

    