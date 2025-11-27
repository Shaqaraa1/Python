
# რიცხვის დადებითობა / უარყოფითობა
# მომხმარებელს შეეკითხე რიცხვი.
# თუ რიცხვი 0-ზე მეტია → "დადებითია"
# თუ რიცხვი 0-ზე ნაკლებია → "უარყოფითია"
# თუ ტოლია 0-ის → "ნულია".

number = int(input("Please enter a number:"))
if number < 0:
    print("The number is negative")
elif number > 0:
    print("The number is positive")