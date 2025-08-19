def generate_power_set(arr):
    n = len(arr)
    power_set = []

    for i in range(2 ** n):
        subset = []
        for j in range(n):
            if i & (1 << j):
                subset.append(arr[j])
        power_set.append(subset)

    return power_set

arr = [1,2,3]
result = generate_power_set(arr)
print("Power set:")
for subset in result:
    print(subset)