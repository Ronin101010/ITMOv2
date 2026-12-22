# Tasks

## 1. Implement limit in play()

- [x] 1.1 Add parameter `max_attempts=10` to `play(length=4, max_attempts=10)` and verify import/run still works (`python bulls_and_cows/main.py`)
- [x] 1.2 Increment attempts only on valid input; after printing bulls/cows, if `attempts >= max_attempts` and `bulls < length`, print defeat message and return. Verify by manual run.

## 2. Add integration tests for play()

- [x] 2.1 Test defeat after 10 valid attempts: monkeypatch `main.generate_secret` to return "1234"; feed 10 valid non-matching guesses; capture stdout (учитывая приглашения `input`) и проверяй подстроками/регекспами без жёстких пробелов, что defeat-сообщение появляется после строки с "Быки/Коровы" на 10-й попытке. Verify with `PYTHONPATH=bulls_and_cows pytest -q`.
- [x] 2.2 Test invalid inputs are not counted: feed invalid guesses перед 10 валидными; учитывать приглашения `input` в stdout; проверять подстроками/регекспами; defeat наступает только после 10 валидных. Verify with pytest.
- [x] 2.3 Test early victory: несколько не совпадающих, затем "1234"; убедиться, что нет defeat-сообщения, победное сообщение печатается; проверки по подстрокам/регекспам. Verify with pytest.

## 3. Housekeeping

- [x] 3.1 Ensure existing 21 unit tests still pass alongside new tests. Run: `PYTHONPATH=bulls_and_cows pytest -q`.
