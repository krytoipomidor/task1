start = int(input("Початок: "))
end = int(input("Кінець: "))
count = 0
for i in range(start, end + 1):
    if i % 3 == 0:
        print(i, end=" ")
        count += 1

print(f"\nВсього чисел, кратних 3: {count}")