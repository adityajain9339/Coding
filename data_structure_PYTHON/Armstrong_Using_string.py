def is_armstrong(num: int) -> bool:
    if num < 0:
        return False

    digits = str(num)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == num


# Example usage
n = int(input("Enter a number: "))
if is_armstrong(n):
    print(f"{n} is an Armstrong number.")
else:
    print(f"{n} is not an Armstrong number.")
