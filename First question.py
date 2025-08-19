def check_odd_even(number):
    if number & 1:
        print(f"{number} is odd")
    else:
        print(f"{number} is even")

num=int(input("enter a number:  "))
check_odd_even(num)