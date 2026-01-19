def sum2numbers(num1, num2):
    return num1 + num2


try:
    a = int(input("num1: "))
    b = int(input("num2: "))
    print("result: ", sum2numbers(a, b))

except ValueError as e:
    print(e)