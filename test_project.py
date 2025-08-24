from project import check_guess, generate_number, save_highscore, load_highscore
import os

def test_check_guess():
    assert check_guess(50, 70) == "Too low"
    assert check_guess(90, 70) == "Too high"
    assert check_guess(33, 33) == "Correct"

def test_generate_number():
    num = generate_number()
    assert 1 <= num <= 100

def test_save_and_load_highscore():
    if os.path.exists("highscore.json"):
        os.remove("highscore.json")
    save_highscore(5)
    assert load_highscore() == 5
    save_highscore(10)
    assert load_highscore() == 5  # still 5
    save_highscore(3)
    assert load_highscore() == 3
