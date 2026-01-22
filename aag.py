units = int(input("Welcome to Our Aag lagao Service!\nEnter The Units of Your Home:"))

if units<=20:
    amount = units * 0
    tax = 30

elif units<=21:
    amount = units * 6.50
    tax = 50

elif units<=31:
    amount = units * 8
    tax = 50

elif units<=51:
    amount = units * 9.50
    tax = 75

else:
    amount = units * 11

print("The total cost = Rs.",amount)