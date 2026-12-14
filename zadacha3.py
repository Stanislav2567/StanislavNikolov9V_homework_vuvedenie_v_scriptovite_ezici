k = int(input("Enter k: "))
if k < 1 or k > 10:
    print("Invalid number.")
else:
    evenResults = 0
    sumResults = 0
    for i in range(1, 11):
        multiplication = k * i
        if multiplication % 2 == 0:
            evenResults += 1
        sumResults += multiplication
        print(f"{k} x {i} = {multiplication}")

    print(f"Even results: {evenResults}")
    print(f"Sum: {sumResults}")
