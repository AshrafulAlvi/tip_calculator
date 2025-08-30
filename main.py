bill = float(input("Hi, what's the total bill amount? "))

tip = int(input("How much would you like to tip? 10? 15? or, 20? "))

total_bill = bill + (bill*tip/100)

print(f"Your total bill is: ${total_bill:.2f}")

split = input("Do you want to split the bill with others? y or n ")

if split.lower() == "y":
    people_count= int(input("How many people you would like to split the bill with? "))
    split_bill = round(total_bill / people_count, 2)
    print(f"Each person will pay {split_bill} dollars.")
else:
    print("Sounds good. Please proceed to the counter to pay your bill")