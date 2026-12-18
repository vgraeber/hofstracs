import os
import sys
import random
import inflect

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minui import App

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)
p = inflect.engine()

#"""
fnames = ["cats.txt", "chickens.txt", "cows.txt", "dogs.txt", "donkeys.txt", "ducks.txt", "horsesandponies.txt", "pigs.txt", "rabbits.txt"]
"""
#testing change:
fnames = ["cats.txt"]
#"""

animalNames = ["cat", "chicken", "cow", "dog", "donkey", "duck", "horse", "pig", "rabbit"]
listData = []

for name in animalNames:
  listData.append({"name": name, "nameTitle": name.title(), "nameTitlePlural": p.plural(name).title(), "correct": 0, "total": 0})

animals = []
numAnimals = []

for fname in fnames:
  os.path.join(here, fname)
  temp = open(fname, 'r')
  f = temp.read()
  flist = f.split('\n')
  animals += flist
  #"""
  numAnimals.append(len(flist))
  """
  #testing change:
  numAnimals = [2, 2, 2, 2, 2, 2, 2, 2, 2]
  #"""
  temp.close()

def show_score(app):
  global prevScreen
  prevScreen = app.current_screen
  scores = app.element("scores")
  scores.set_items(listData)
  app.show_screen("Score")

def go_back(app):
  app.show_screen(prevScreen)

def new_animal(app):
  global currAnimal
  #"""
  currAnimal = random.randint(0, len(animals))
  """
  #testing change:
  currAnimal = 0
  #"""
  app.set("animal", animals[currAnimal])
  app.set("answer", "")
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
    listData[realAnswerIndex]["correct"] += 1
  else:
    app.set("result", f"You were incorrect. The {animal} is a {animalNames[realAnswerIndex]}.")
  listData[realAnswerIndex]["total"] += 1
  animals.pop(currAnimal)
  app.show_screen("Result")

def is_answer(app, answers):
  app.set("answer", f"{answers["name"]}")

def create_app():
  app = App.from_file(
    os.path.join(here, "app.xml"),
    handlers={
      "show_score": show_score,
      "go_back": go_back,
      "new_animal": new_animal,
      "is_answer": is_answer,
      "submit_answer": submit_answer,
    },
    data={"listData": listData},
  )
  app.show_screen("Start")
  return app

if __name__ == "__main__":
  create_app().run()