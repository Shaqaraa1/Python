# Nested if – გამოცდის შეფასება
# მომხმარებელს შეეკითხე ქულა (0–100).
# თუ ქულა 60-ზე ნაკლებია → "ჩაჭრილი ხარ".
# თუ ქულა 60-ზე მეტი ან ტოლია → მერე nested if:
# თუ ქულა 90-ზე მეტი ან ტოლია → "შესანიშნავია"
# თუ არა → "ჩააბარე, მაგრამ შეგიძლია უკეთესიც"



score = input("Please enter your score ( 0 - 100)")
if score < 60:
    print("you have failed")
elif score >=60:
    print("you have passed")
elif score >= 90:
    print("excellent")