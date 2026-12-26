def is_armstrong_math(num: int) -> bool:
    if num < 0:
        return False

    # Count the number of digits
    temp = num
    digits_count = 0
    while temp > 0:
        digits_count += 1
        temp //= 10

    # Handle 0 explicitly since the loop above gives 0 digits
    if num == 0:
        digits_count = 1

    # Sum each digit raised to digits_count
    temp = num
    total = 0
    while temp > 0:
        digit = temp % 10
        total += digit ** digits_count
        temp //= 10

    return total == num


# Example usage
n = int(input("Enter a number: "))
print("Armstrong number" if is_armstrong_math(n) else "Not an Armstrong number")
