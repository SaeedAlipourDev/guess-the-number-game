import json

from guess_the_number_game import (
    evaluate_guess,
    load_scores,
    play_round,
    update_scores,
)


class TestEvaluateGuess:
    def test_guess_too_low(self):
        assert evaluate_guess(50, 10) == "higher"

    def test_guess_too_high(self):
        assert evaluate_guess(50, 90) == "lower"

    def test_guess_correct(self):
        assert evaluate_guess(50, 50) == "correct"


class TestLoadScores:
    def test_missing_file_returns_empty_dict(self, tmp_path):
        assert load_scores(tmp_path / "missing.json") == {}

    def test_corrupt_file_returns_empty_dict(self, tmp_path):
        bad = tmp_path / "bad.json"
        bad.write_text("{not valid json", encoding="utf-8")
        assert load_scores(bad) == {}

    def test_valid_file_is_loaded(self, tmp_path):
        f = tmp_path / "scores.json"
        f.write_text(json.dumps({"alice": 7}), encoding="utf-8")
        assert load_scores(f) == {"alice": 7}


class TestUpdateScores:
    def test_first_score_is_saved(self):
        scores, new_best = update_scores({}, "alice", 9)
        assert scores == {"alice": 9}
        assert new_best is True

    def test_better_score_replaces_old(self):
        scores, new_best = update_scores({"alice": 9}, "alice", 4)
        assert scores["alice"] == 4
        assert new_best is True

    def test_worse_score_is_ignored(self):
        scores, new_best = update_scores({"alice": 4}, "alice", 8)
        assert scores["alice"] == 4
        assert new_best is False


class TestPlayRound:
    def test_round_ends_when_number_is_found(self, monkeypatch, capsys):
        """Simulate a full round with scripted guesses (10 -> 90 -> 50 -> 42)."""
        guesses = iter([10, 90, 50, 42])
        monkeypatch.setattr("builtins.input", lambda prompt="": str(next(guesses)))
        monkeypatch.setattr("guess_the_number_game.random.randint", lambda a, b: 42)

        attempts = play_round(1, 100)

        assert attempts == 4
        output = capsys.readouterr().out
        assert "Hell yeah" in output
        assert "Go higher" in output
