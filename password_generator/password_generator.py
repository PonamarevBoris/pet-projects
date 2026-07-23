import random
import string
import secrets  # для криптостойкой генерации (рекомендуется)

def generate_password(
    length: int = 12,
    use_letters: bool = True,
    use_digits: bool = True,
    use_symbols: bool = True,
    use_secrets: bool = True
) -> str:
    """
    Генерирует случайный пароль заданной длины и сложности.

    Аргументы:
        length (int): Длина пароля (минимум 1).
        use_letters (bool): Включать буквы (латиница, верхний и нижний регистр).
        use_digits (bool): Включать цифры.
        use_symbols (bool): Включать специальные символы.
        use_secrets (bool): Использовать secrets.choice (безопаснее) вместо random.choice.

    Возвращает:
        str: Сгенерированный пароль.

    Исключения:
        ValueError: если длина меньше 1 или не выбран ни один набор символов.
    """
    if length < 1:
        raise ValueError("Длина пароля должна быть не менее 1")

    # Определяем наборы символов
    letters = string.ascii_letters          # 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
    digits = string.digits                  # '0123456789'
    symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?/" # можно расширить

    # Собираем доступные наборы в список
    char_sets = []
    if use_letters:
        char_sets.append(letters)
    if use_digits:
        char_sets.append(digits)
    if use_symbols:
        char_sets.append(symbols)

    if not char_sets:
        raise ValueError("Должен быть выбран хотя бы один тип символов")

    # Выбираем функцию для случайного выбора (secrets или random)
    choice_func = secrets.choice if use_secrets else random.choice

    # Гарантируем, что пароль будет содержать хотя бы один символ из каждого выбранного набора
    # Для этого сначала выбираем по одному символу из каждого набора
    password_parts = [choice_func(char_set) for char_set in char_sets]

    # Оставшиеся позиции заполняем случайными символами из общего пула
    all_chars = ''.join(char_sets)
    remaining_length = length - len(password_parts)
    if remaining_length > 0:
        password_parts.extend(choice_func(all_chars) for _ in range(remaining_length))

    # Перемешиваем полученные символы, чтобы порядок был случайным
    random.shuffle(password_parts)  # shuffle работает с list, даже если использовали secrets

    return ''.join(password_parts)


def main():
    """Интерактивная обёртка для генерации паролей."""
    print("=== Генератор паролей ===")
    try:
        length = int(input("Введите длину пароля (по умолчанию 12): ") or 12)
    except ValueError:
        length = 12
        print("Использую длину 12.")

    # Запрашиваем типы символов
    use_letters = input("Включать буквы? (y/n, по умолчанию y): ").strip().lower() != 'n'
    use_digits = input("Включать цифры? (y/n, по умолчанию y): ").strip().lower() != 'n'
    use_symbols = input("Включать специальные символы? (y/n, по умолчанию y): ").strip().lower() != 'n'

    # Спрашиваем про метод генерации
    use_secrets = input("Использовать криптостойкий генератор (рекомендуется)? (y/n, по умолчанию y): ").strip().lower() != 'n'

    try:
        password = generate_password(length, use_letters, use_digits, use_symbols, use_secrets)
        print(f"\nСгенерированный пароль: {password}")
        print(f"Длина: {len(password)}")
    except ValueError as e:
        print(f"Ошибка: {e}")


if __name__ == "__main__":
    main()