def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("除數不可為 0")
    return a / b


def average(numbers):
    if not numbers:
        raise ValueError("無法計算空 list 的平均")
    return sum(numbers) / len(numbers)


if __name__ == "__main__":
    firstNumber = float(input("第一個數字: "))
    secondNumber = float(input("第二個數字: "))
    print("加:", add(firstNumber, secondNumber))
    print("減:", subtract(firstNumber, secondNumber))
    print("乘:", multiply(firstNumber, secondNumber))
    try:
        print("除:", divide(firstNumber, secondNumber))
    except ValueError as error:
        print("除:", error)
