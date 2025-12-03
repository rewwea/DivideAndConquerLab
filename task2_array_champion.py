def find_champion(arr):
    """
    Возвращает максимальный элемент массива методом Разделяй и Властвуй.
    """
    # Базовый случай — один элемент
    if len(arr) == 1:
        return arr[0]

    # РАЗДЕЛЯЙ — делим массив пополам
    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    # ВЛАСТВУЙ — рекурсивно ищем чемпионов в левой и правой части
    max_left = find_champion(left)
    max_right = find_champion(right)

    # КОМБИНИРУЙ — финальная битва чемпионов :)
    return max(max_left, max_right)


if __name__ == "__main__":
    arr = list(map(int, input("Введите числа через пробел: ").split()))
    print("Чемпион массива:", find_champion(arr))