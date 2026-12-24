import re
import builtins
import main as main_mod


def _patch_secret(monkeypatch, value="1234"):
    # main.play references name `generate_secret` from main module
    monkeypatch.setattr(main_mod, "generate_secret", lambda length=4: value)


def _patch_input(monkeypatch, answers):
    it = iter(answers)

    def _fake_input(prompt=""):
        return next(it)

    monkeypatch.setattr(builtins, "input", _fake_input)


def test_defeat_after_10_valid_attempts(monkeypatch, capsys):
    _patch_secret(monkeypatch, "1234")
    guesses = [
        "5678",
        "5670",
        "9012",
        "3456",
        "7890",
        "2468",
        "1357",
        "8901",
        "0192",
        "2301",
    ]
    _patch_input(monkeypatch, guesses)

    main_mod.play(length=4, max_attempts=10)

    out = capsys.readouterr().out
    # Order: last bulls/cows line before defeat message
    defeat_idx = out.find("Попытки закончились.")
    assert defeat_idx != -1
    last_bulls_idx = out.rfind("Быки:")
    assert last_bulls_idx != -1
    assert last_bulls_idx < defeat_idx
    # Secret revealed
    assert "Загаданное число: 1234" in out


def test_invalid_inputs_not_counted(monkeypatch, capsys):
    _patch_secret(monkeypatch, "1234")
    invalids = ["12a4", "1123", "", "123"]
    valids = [
        "5678",
        "5670",
        "9012",
        "3456",
        "7890",
        "2468",
        "1357",
        "8901",
        "0192",
        "2301",
    ]
    _patch_input(monkeypatch, invalids + valids)

    main_mod.play(length=4, max_attempts=10)

    out = capsys.readouterr().out
    # Count bulls/cows lines (one per valid attempt)
    bulls_lines = len(re.findall(r"Быки:\s*\d+", out))
    assert bulls_lines == 10
    assert "Попытки закончились." in out


def test_victory_suppresses_defeat(monkeypatch, capsys):
    _patch_secret(monkeypatch, "1234")
    guesses = ["5678", "0189", "4321", "1234"]
    _patch_input(monkeypatch, guesses)

    main_mod.play(length=4, max_attempts=10)

    out = capsys.readouterr().out
    assert "Победа!" in out
    assert "Попытки закончились." not in out
