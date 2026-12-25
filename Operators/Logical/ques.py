# online shopping discount eligibility...
order_amount = float(input("Enter order amount: "))
is_premium = bool(int (input("Premium Member(0/1): ")))
is_first_time = bool(int(input("First user(0/1): ")))

# False   and   True   or    False

eligible = (order_amount >= 2000) and (is_premium) or (is_first_time)


print("Eligible: ", eligible)