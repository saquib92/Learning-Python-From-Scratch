age = int(input("Enter your age: "))

if age >= 18:
    print("You are eligible to vote.")
    print("Thank you for your interest in the democratic process.")
elif age == 18:
    print("Lets schedule your voter registration.")
elif age == 0:
    print("Hey, you are just born!")
else: 
    print("You are not eligible to vote.")
    print("Please wait until you reach the age of 18 to participate in the democratic process.")

print("This statement is always executed.")