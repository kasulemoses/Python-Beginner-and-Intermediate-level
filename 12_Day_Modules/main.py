import mymodule
from mymodule import sum_two_nums, gravity
from mymodule import generate_full_name as full_name

print(mymodule.generate_full_name('Amina', 'Nakato'))  # Amina Nakato
print(sum_two_nums(1, 9))  # 10
print(100 * gravity)  # 981.0
print(full_name('Moses', 'Okello'))  # Moses Okello
