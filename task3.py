print("Вводьте числа (0 — закінчити)")
count = 0
total = 0
while True:
    x = int(input(""))
    if x == 0:
        break
    count += 1
    total += x

if count > 0:
    average = total / count
    print(f"Кількість чисел: {count}")
    print(f"Сума: {total}")
    print(f"Середнє: {average:.2f}")
else:
    print("Ви не ввели жодного числа")