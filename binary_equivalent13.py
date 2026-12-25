def main():
    n = int(input("Enter a number: "))
    flag = True

    while n > 0:
        digit = n % 10

        if digit != 0 and digit != 1:
            flag = False
            break

        n = n // 10

    if flag:
        print("Binary number")
    else:
        print("Not a binary number")


if __name__ == "__main__":
    main()