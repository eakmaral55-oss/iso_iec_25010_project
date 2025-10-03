from src.before import User

# Создаём объект пользователя
user = User("Акмарал", 20)

# Тест 1 — приветствие
print(user.greet())  # Привет, Акмарал!

# Тест 2 — проверка возраста
assert user.is_adult() == True
print("✅ Проверка возраста пройдена")

# Тест 3 — смена имени
user.change_name("Айгүл")
assert user.name == "Айгүл"
print("✅ Имя успешно изменено")

# Тест 4 — день рождения
user.birthday()
assert user.age == 21
print("✅ День рождения увеличил возраст")

# Тест 5 — несовершеннолетний
teen = User("Али", 15)
assert teen.is_adult() == False
print("✅ Подросток не считается взрослым")

