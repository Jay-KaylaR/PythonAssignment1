cars = ["jeep", "suv", "sedan"]
car = input("Enter a car type: ").lower()

if car in cars:
    print("We have that car type!")
else:
    print("Sorry, not available.")
