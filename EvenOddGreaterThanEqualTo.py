answer = int(input("Enter a number: "))

if answer % 2 == 0:
    print("The number", answer,"is even")
else:
    print("The number", answer,"is odd")

answer1 = int(input("Enter your first number: "))
answer2 = int(input("Enter your second number: "))

if answer1 < answer2:
    print(answer2,"is greater than", answer1)
else:
    print(answer1,"is greater than", answer2)

if answer1 == answer2:
    print(answer1,"is equal to", answer2)
