student = {"name": "Ali", "age": 17, "grade": "11"}
print("Name : ",student["name"])
print("Age : ",student["age"])
print("Grade : ",student["grade"])

print("_"*30)

prices = {"apple": 3, "banana": 2}
prices ["mango"] = 5
prices["apple"] = 4
print(prices)

print("_"*30)

user = {"name": "Sara", "email": "sara@example.com", "city": "Jeddah"}
print(list(user.keys()))
print("name' in dict:", "name" in user)
print("phone' in dict:", "phone" in user)

print("_"*30)

company = {
    "ceo": "Ahmed",
    "departments": {
        "engineering": {
            "manager": "Sara",
            "team_size": 12,
            "projects": ["Backend API", "Mobile App"],
        },
        "design": {
            "manager": "Omar",
            "team_size": 5,
            "projects": ["Website Redesign"],
        },
    },
}
print(f"CEO: {company["ceo"]}")
print(f"Engineering manager: {company["departments"]["engineering"]["manager"]}")
print(f"Design team size: {company["departments"]["design"]["team_size"]}")
print(f"First engineering project: {company["departments"]["engineering"]["projects"][0]}")
total_team_size = company["departments"]["engineering"]["team_size"] + company["departments"]["design"]["team_size"]
print(f"Total team size: {total_team_size}")
company["departments"]["design"]["team_size"] = 6
company["departments"]["marketing"] = {
    "manager": "Lina",
    "team_size": 3,
    "projects": []
}
print(f"Marketing: {company["departments"]["marketing"]}")

print("_"*30)

inventory = {"laptop": 5, "mouse": 10, "keyboard": 0}
orders = [
    ("laptop", 2),
    ("mouse", 15),
    ("keyboard", 1),
    ("monitor", 3),
]

for product, qty in orders:
    match product:
        case _ if product not in inventory:
            print(f"{product}: not in inventory")
        case _ if inventory[product] >= qty:
            inventory[product] -= qty
            print(f"{product}: shipped {qty}, {inventory[product]} left")
        case _:
            print(f"{product}: only {inventory[product]} in stock, cannot ship {qty}")
