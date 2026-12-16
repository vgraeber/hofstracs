import os
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minui import App

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)

fnames = ["cats.txt", "chickens.txt", "cows.txt", "dogs.txt", "donkeys.txt", "ducks.txt", "horsesandponies.txt", "pigs.txt", "rabbits.txt"]
animalNames = ["cat", "chicken", "cow", "dog", "donkey", "duck", "horse", "pig", "rabbit"]

animals = []
numAnimals = []
animalScores = [1]

for fname in fnames:
  os.path.join(here, fname)
  temp = open(fname, 'r')
  f = temp.read()
  flist = f.split('\n')
  animals += flist
  numAnimals.append(len(flist))
  animalScores.append([0, 0])
  temp.close()

def update_scores():
  for i in range(len(animalNames)):
    idName = animalNames[i] + "Score"
    correct = animalScores[i + 1][0]
    total = animalScores[i + 1][1]
    app.set(idName, f"{correct}/{total}")

def show_score(app):
  update_scores()
  global prevScreen
  prevScreen = app.current_screen
  app.show_screen("Score")

def go_back(app):
  app.show_screen(prevScreen)

def get_rand_animal():
  return random.randint(0, len(animals))

def new_animal(app):
  global currAnimal
  currAnimal = get_rand_animal()
  app.set("animal", animals[currAnimal])
  app.set("answer", "")
  app.set("progressAnimal", f"{animalScores[0]}")
  app.show_screen("Animal")

def get_real_answer_index():
  s = 0
  for i in range(len(animalNames)):
    s += numAnimals[i]
    if (currAnimal < s):
      numAnimals[i] -= 1
      return i

def submit_answer(app):
  answer = app.get("answer")
  if (answer == ""):
    app.set("error", "Please select an animal.")
    return
  realAnswerIndex = get_real_answer_index()
  animal = app.get("animal")
  if (answer == animalNames[realAnswerIndex]):
    app.set("result", f"You were correct! The {animal} is a {animalNames[realAnswerIndex]}!")
    animalScores[realAnswerIndex + 1][0] += 1
    animalScores[realAnswerIndex + 1][1] += 1
  else:
    app.set("result", f"You were incorrect. The {animal} is a {animalNames[realAnswerIndex]}.")
    animalScores[realAnswerIndex + 1][1] += 1
  app.set("progress", f"{animalScores[0]}")
  animalScores[0] += 1
  app.show_screen("Result")

def is_cat(app):
  app.set("answer", "cat")

def is_chicken(app):
  app.set("answer", "chicken")

def is_cow(app):
  app.set("answer", "cow")

def is_dog(app):
  app.set("answer", "dog")

def is_donkey(app):
  app.set("answer", "donkey")

def is_duck(app):
  app.set("answer", "duck")

def is_horse(app):
  app.set("answer", "horse")

def is_pig(app):
  app.set("answer", "pig")

def is_rabbit(app):
  app.set("answer", "rabbit")

if __name__ == "__main__":
  app = App.from_file(
    os.path.join(here, "app.xml"),
    handlers={
      "show_score": show_score,
      "go_back": go_back,
      "new_animal": new_animal,
      "is_cat": is_cat,
      "is_chicken": is_chicken,
      "is_cow": is_cow,
      "is_dog": is_dog,
      "is_donkey": is_donkey,
      "is_duck": is_duck,
      "is_horse": is_horse,
      "is_pig": is_pig,
      "is_rabbit": is_rabbit,
      "submit_answer": submit_answer,
    },
  )
  app.show_screen("Start")
  app.run()