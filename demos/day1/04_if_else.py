cups_of_tea_today = int(input("how many cups of tea have you had today?: "))
cups_of_coffee_today = int(input("how many cups of coffee have you had today?: "))

if (cups_of_tea_today + cups_of_coffee_today) <= 3:
    user_happy = "Maybe?"
elif 3 < (cups_of_tea_today + cups_of_coffee_today) <= 5:
    user_happy = "Likely"
else:
    user_happy = "Most Definitely!"
print(user_happy)

