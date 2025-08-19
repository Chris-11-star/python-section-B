import time

n = 123456

start = time.time()
for _ in range(1000000):
    x = n * 2
end = time.time()
print("Multiplication time:", end - start)

start = time.time()
for _ in range(1000000):
    x = n << 1
end = time.time()
print("Left shift time:", end - start)
