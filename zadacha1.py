N = int(input("Enter N: "))
if N <= 0:  
    print("Invalid number.")
else:
    positiveCount = 0
    negativeCount = 0
    equalZero = 0
    for i in range(N):
        number = int(input(f"Enter number {i+1}: "))
        if number > 0:
            positiveCount += 1
        elif number < 0:
            negativeCount += 1
        else:
            equalZero += 1
    print(f"Negative: {negativeCount}")
    print(f"Positive: {positiveCount}")
    print(f"Equal to zero: {equalZero}")