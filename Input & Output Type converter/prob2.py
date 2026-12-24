product = input("Enter your product name:")
price = float(input("Enter price of product:"))
quantity = int(input("Enter products count:"))
discount = float (input("Enter applicable discount:"))

total = (price * quantity) - discount

print("Total Ammount:", total)