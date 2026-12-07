number = int(input("Введіть натуральне число: "))

is_even = number & 1 == 0
is_power_of_two = number > 0 and number & (number - 1) == 0
set_bits = bin(number).count("1")
lowest_bit = number & -number
bit_length = number.bit_length()

print(f"Число: {number} ({bin(number)})")
print(f"Парне: {is_even}")
print(f"Степінь двійки: {is_power_of_two}")
print(f"Кількість встановлених бітів: {set_bits}")
print(f"Молодший встановлений біт: {lowest_bit}")
print(f"Довжина двійкового запису: {bit_length}")