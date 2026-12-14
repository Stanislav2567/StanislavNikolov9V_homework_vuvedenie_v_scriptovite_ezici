N = int(input("Enter N: "))
if N < 1:
    print("Invalid number.")
else:
    SumOneToN = 0
    SumOneToNEven = 0
    MultiplyOneToN = 1
    for i in range(1, N + 1):
        SumOneToN += i
        MultiplyOneToN *= i
        if i % 2 == 0:
            SumOneToNEven += i
    print(f"Sum 1 to N: {SumOneToN}")
    print(f"Sum 1 to N even: {SumOneToNEven}")
    print(f"Multiply 1 to N: {MultiplyOneToN}")