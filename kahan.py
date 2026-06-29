print("welcome to bill splitter app")

bill_amount = float(input("enter the total bil amount: "))
numbar_of_people = int(input("enter the numbar of peopel: "))
the_percentage = int(input("enter the tip percentage: "))
print(" ")

tip_amount = bill_amount * the_percentage / 500
total_amount = bill_amount + tip_amount
amount_per_person = total_amount / numbar_of_people
print(" ")

print(f"tip amount: {tip_amount:.2f}")
print(f"total amount: {total_amount:.2f}")
print(f"amount per person: {amount_per_person:.2f}")
print(" ")

another_calculation = input("do you want to do another calculation? (yes/no): ")

if another_calculation.lower() == "yes":
    bill_amount = float(input("enter the total bil amount: "))
    numbar_of_people = int(input("enter the numbar of peopel: "))
    the_percentage = int(input("enter the tip percentage: "))
    print(" ")

    tip_amount = bill_amount * the_percentage / 500
    total_amount = bill_amount + tip_amount
    amount_per_person = total_amount / numbar_of_people
    print(" ")

    print(f"tip amount: {tip_amount:.2f}")
    print(f"total amount: {total_amount:.2f}")
    print(f"amount per person: {amount_per_person:.2f}")
