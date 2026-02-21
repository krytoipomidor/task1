n = int(input("Введіть число: "))
print(f"Таблиця множення для {n}:")
for i in range(1, 11):
    print(f"{n} × {i:2} = {n * i:3}")