def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


def average(numbers):
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    firstNumber = float(input("第一個數字: "))
    secondNumber = float(input("第二個數字: "))
    print("加:", add(firstNumber, secondNumber))
    print("減:", subtract(firstNumber, secondNumber))
    print("乘:", multiply(firstNumber, secondNumber))
    print("除:", divide(firstNumber, secondNumber))
