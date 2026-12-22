# Design

## Decisions

- Формат стартового сообщения: `Доступно попыток: {max_attempts}`.
- Формат напоминания после валидного хода (если не победа и не поражение): `Осталось попыток: {remaining_attempts}`.
- Порядок вывода при валидном ходе: печать "Быки/Коровы" → проверка победы → если не победа, при достижении лимита — поражение; иначе печатать напоминание с оставшимися попытками.

### Взаимодействие (Mermaid)

```mermaid
sequenceDiagram
  participant U as Пользователь
  participant M as main.play
  participant G as game (валидация/подсчёт)

  U->>M: старт игры
  M->>U: Доступно попыток: {max_attempts}

  loop до победы или поражения
    U->>M: ввод guess
    M->>G: is_valid_guess(guess)
    alt невалидный ввод
      M->>U: Нужно {length} уникальных цифр.
    else валидный ввод
      M->>G: count_bulls_and_cows(secret, guess)
      M->>U: Быки: X, Коровы: Y
      alt победа (bulls == length)
        M->>U: Победа! Попыток: {attempts}. Загадано: {secret}
        M-->>U: завершение
      else достигнут лимит (attempts >= max_attempts)
        M->>U: Попытки закончились. Загаданное число: {secret}
        M-->>U: завершение
      else продолжаем игру
        M->>U: Осталось попыток: {max_attempts - attempts}
      end
    end
  end
```
