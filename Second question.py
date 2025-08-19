def count_set_bits(n):
    count = 0
    while n:
        count+= n & 1
        n >>=1
    return count

num = int(input("enter an integer:  "))
set_bits = count_set_bits(num)
print(f"the binary presantation of that {num} is {set_bits}")