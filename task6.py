days = int(input("Кількість днів для аналізу: "))
bruh = 15000
total_sales = 0
max_sales = 0
successful_days = 0
sales_list = []
print(f"Вводьте суму продажів за кожен день (поріг успіху = {bruh} грн)\n")

for day in range(1, days + 1):
    sales = float(input(f"День {day}: "))
    sales_list.append(sales)

    total_sales += sales
    if sales > max_sales:
        max_sales = sales
    if sales > bruh:
        successful_days += 1

if days > 0:
    avg_sales = total_sales / days
    print(f"Загальний дохід за {days} днів: {total_sales:,.2f} грн")
    print(f"Середній дохід за день:     {avg_sales:,.2f} грн")
    print(f"Максимальний дохід за день: {max_sales:,.2f} грн")
    print(f"Кількість успішних днів (> {bruh} грн): {successful_days} з {days}")
    print(f"Відсоток успішних днів:     {successful_days / days * 100:.1f}%")
else:
    print("")