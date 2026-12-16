import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app
from minui.testing import (
  check, click, click_in_row, launch, rows_of, run_tests, scroll_position, scroll_to_bottom, scroll_to_top, set_text, text_of, visible,
)

def start():
  return launch(create_app())

def test_starting_the_game_gets_an_animal(app):
  click(app, "start")
  assert text_of(app, "animal") == "Abyssinian", text_of(app, "animal")

def test_empty_answers_not_allowed(app):
  click(app, "submit")
  assert text_of(app, "error") == "Please select an animal.", text_of(app, "error")

def test_clicking_an_answer_button_works(app):
  click_in_row(app, "answers", 8, "animalName")
  assert text_of(app, "answer") == "rabbit"

def test_scores_are_displayed(app):
  click(app, "score1")
  assert app.current_screen == "Score"
  assert not visible(app, "animal")

def test_back_button_works(app):
  click(app, "back")
  assert app.current_screen == "Animal"
  assert not visible(app, "scores")

def test_incorrect_answers_responded_to(app):
  click(app, "submit")
  assert text_of(app, "result") == "You were incorrect. The Abyssinian is a cat.", text_of(app, "result")

def test_scores_update_for_incorrect(app):
  click(app, "score2")
  assert text_of(app, "scores[0].animalScore") == "Cats: 0/1", text_of(app, "scores[0].animalScore")

def test_continue_gets_new_animal(app):
  click(app, "continue")
  assert text_of(app, "animal") == "Aegean", text_of(app, "animal")

def test_correct_answers_responded_to(app):
  click_in_row(app, "answers", 0, "animalName")
  click(app, "submit")
  assert text_of(app, "result") == "You were correct! The Aegean is a cat!", text_of(app, "result")

def test_scores_update_for_correct(app):
  click(app, "score2")
  assert text_of(app, "scores[0].animalScore") == "Cats: 1/2", text_of(app, "scores[0].animalScore")

if __name__ == "__main__":
  sys.exit(run_tests(setup=start))