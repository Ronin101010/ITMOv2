from game import generate_secret, count_bulls_and_cows, is_valid_guess


def play(length: int = 4, max_attempts: int = 10) -> None:
    """Interactive Bulls and Cows game.

    - Counts only valid guesses as attempts
    - After printing bulls/cows, checks for victory first; if not victory and
      attempts reached max_attempts, prints defeat message and exits.
    """
    secret = generate_secret(length)
    attempts = 0
    print(f"Я загадал {length} уникальных цифр. Первая — не 0.")

    while True:
        guess = input("Ваш вариант: ").strip()
        if not is_valid_guess(guess, length):
            print(f"Нужно {length} уникальных цифр.")
            continue

        attempts += 1
        bulls, cows = count_bulls_and_cows(secret, guess)
        print(f"  Быки: {bulls}, Коровы: {cows}")

        # Victory check goes first
        if bulls == length:
            print(f"Победа! Попыток: {attempts}. Загадано: {secret}")
            return

        # If no victory, check attempts limit
        if attempts >= max_attempts:
            print(f"Попытки закончились. Загаданное число: {secret}")
            return


if __name__ == "__main__":
    play()
