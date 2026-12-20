# def is_palindrome_math(num: int) -> bool:
#     if num < 0 or (num % 10 == 0 and num != 0):
#         return False

#     original = num
#     reversed_num = 0

#     while num > 0:
#         digit = num % 10
#         reversed_num = reversed_num * 10 + digit
#         num //= 10

#     return original == reversed_num


# # Example usage
# n = int(input("Enter a number: "))
# print("Palindrome" if is_palindrome_math(n) else "Not a palindrome")
