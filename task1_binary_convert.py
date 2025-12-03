def to_binary(n: int) -> str:
    if n == 0:
        return "0"

    bits = []  # здесь будем хранить остатки

    # Цикл работает по принципу "Уменьшай и властвуй"
    while n > 0:
        remainder = n % 2  # ВЛАСТВУЙ — получаем бит
        bits.append(str(remainder))
        n //= 2  # РАЗДЕЛЯЙ — уменьшаем задачу ровно в 2 раза

    # КОМБИНИРУЙ — остатки в обратном порядке
    bits.reverse()
    return "".join(bits)


if __name__ == "__main__":
    num = int(input("Введите число: "))
    print("Двоичное представление:", to_binary(num))