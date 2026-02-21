n = int(input("Введіть n: "))
sum = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        sum += i

print(f"Сума всіх парних чисел від 1 до {n} = {sum}")