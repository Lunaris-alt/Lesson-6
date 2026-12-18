print("Your Smart School Day Planner")
print("You will be asked some questions, answer them.\n")

day = input("What day is it today: ").strip().capitalize()
weather = input("What is today's weather? (sunny, rainy, cloudy): ").strip().lower()
homework = input("Have you done your homework? (yes/no): ").strip().lower()

print(f"==== Your plan for {day} ====")
print("-" * 35)

if day in ("Saturday", "Sunday"):
    print("Day time: Weekend, enjoy your day!")
elif day == "Monday":
    print("Day time: First school day of the week, all the best!")
elif day == "Friday":
    print("Day time: Last day of school, remmember to return your library books!")
elif day in("Tuesday", "Wednesday", "Thursday"):
    print("Day time: Regular school day, stay focused!")
else:
    print("Day not recognised!")

if weather == "sunny" and homework == "yes":
    print("Weather is sunny and homework is done, enjoy in the sun!")

if weather == "rainy" or weather == "cloudy":
    print("It may get wet outside, grab your umbrella!")

if not (homework == "yes"):
    print("You have homework left, make sure to complete it!")

if weather == "rainy" and not (homework == "yes"):
    print("Best plan: Stay inside, finish the homework and enjoy your favourite show!")
elif weather == "sunny" and homework == "yes" and not (day in ("Saturday, Sunday")):
    print("Best plan: Homework is done, you are set for a great school day!")
elif day in ("Saturday, Sunday") and weather == "Sunny":
    print("Best plan: It's weekend and the weather is sunny, enjoy!")
else:
    print("Take it one step at a time, have a great day!")

