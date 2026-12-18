def blocks(n):
    return 0 if n <= 0 else blocks(n-1) + n


print(blocks(8))
print(blocks(0))
print(blocks(-1))
print(blocks(1))
print(blocks(990))


def sum_of_digits(n):
    return n if n <= 10 else sum_of_digits(n // 10) + (n % 10)


print(sum_of_digits(1234))


def is_palindrome(s):
    if len(s) <= 1:
        return True
    elif s[0] != s[-1]:
        return False
    else:
        return is_palindrome(s[1:-1])


print(is_palindrome("racecar"))
print(is_palindrome("hello"))
print(is_palindrome("madam"))
print(is_palindrome("level"))
print(is_palindrome("a"))
print(is_palindrome(""))
