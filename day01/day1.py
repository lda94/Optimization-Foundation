from math import sqrt

def fizzbuzz(n: int) -> list:
    a = []
    # Return a list for numbers 1..n
    for i in range(1, n + 1):
        if (i % 3 == 0 and i % 5 == 0):
            a.append("FizzBuzz")
        elif (i % 3 == 0):
            a.append("Fizz")
        elif (i % 5 == 0):
            a.append("Buzz")
        else:
            a.append(i)

    return a


def is_prime(n: int) -> bool:
    if (n < 2): 
        return False
    # Return True if n is prime, False otherwise
    for i in range(2, int(sqrt(n)) + 1):
        if (n % i == 0):
            return False
    return True


def primes_up_to(n: int) -> list[int]:
    a = []
    # Return a list of all primes <= n
    for i in range(n + 1):
        if (is_prime(i)):
            a.append(i)
    return a


def digit_sum(n: int) -> int:
    n = abs(n)
    # Return the sum of the digits of n
    if (n == 0):
        return 0
    sum = 0
    while (n > 0):
        sum += n % 10
        n //= 10
    return sum


if __name__ == "__main__":
    # Add at least 5 assert tests per function below

    # fizzbuzz tests
    assert fizzbuzz(0) == []
    assert fizzbuzz(1) == [1]
    assert fizzbuzz(3) == [1, 2, "Fizz"]
    assert fizzbuzz(5) == [1, 2, "Fizz", 4, "Buzz"]
    assert fizzbuzz(15)[-1] == "FizzBuzz" and len(fizzbuzz(15)) == 15

    # is_prime tests
    assert is_prime(-7) is False
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(2) is True
    assert is_prime(9) is False
    assert is_prime(29) is True

    # primes_up_to tests
    assert primes_up_to(-5) == []
    assert primes_up_to(1) == []
    assert primes_up_to(2) == [2]
    assert primes_up_to(10) == [2, 3, 5, 7]
    assert primes_up_to(11) == [2, 3, 5, 7, 11]

    # digit_sum tests
    assert digit_sum(0) == 0
    assert digit_sum(7) == 7
    assert digit_sum(1234) == 10
    assert digit_sum(1005) == 6
    assert digit_sum(-123) == 6

    print("All tests passed!")