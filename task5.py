something = int(input("Початкова сума (грн): "))
percent = int(input("Річна відсоткова ставка (%): "))
years = int(input("Кількість років: "))
current = something
print("\nРік: Сума на кінець року")

for year in range(1, years + 1):
    current += current * (percent / 100)
    print(f"{year:4}: {current:,.2f} грн")

print(f"\nКінцева сума після {years} років: {current:,.2f} грн")