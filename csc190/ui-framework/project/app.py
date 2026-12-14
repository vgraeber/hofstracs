import os
import sys
import random

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from minui import App

temp = open("project/cats.txt", 'r')
cats = temp.read()
cats = cats.split('\n')
temp.close()

temp = open("project/dogs.txt", 'r')
dogs = temp.read()
dogs = dogs.split('\n')
temp.close()

temp = open("project/horses.txt", 'r')
horses = temp.read()
horses = horses.split('\n')
temp.close()

temp = open("project/ponies.txt", 'r')
ponies = temp.read()
ponies = ponies.split('\n')
temp.close()

animals = cats + dogs + horses + ponies
numAnimals = [len(cats), len(dogs), len(horses), len(ponies)]
progress = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

def get_rand_animal():
  return random.randint(0, len(animals))

def new_animal(app):
  global currAnimal
  currAnimal = get_rand_animal()
  app.set("animal", animals[currAnimal])
  app.set("answer", "")
  app.set("progressAnimal", f"{progress[0]}/10")
  app.show_screen("Animal")

def is_cat(app):
  app.set("answer", "cat")

def is_dog(app):
  app.set("answer", "dog")

def is_horse(app):
  app.set("answer", "horse")

def is_pony(app):
  app.set("answer", "pony")

def get_real_answer():
  if (currAnimal < numAnimals[0]):
    numAnimals[0] -= 1
    return "cat"
  elif (currAnimal < (numAnimals[0] + numAnimals[1])):
    numAnimals[1] -= 1
    return "dog"
  elif (currAnimal < (numAnimals[0] + numAnimals[1] + numAnimals[2])):
    numAnimals[2] -= 1
    return "horse"
  elif (currAnimal < (numAnimals[0] + numAnimals[1] + numAnimals[2] + numAnimals[3])):
    numAnimals[3] -= 1
    return "pony"
  else:
    print("error, invalid animal")

def submit_answer(app):
  answer = app.get("answer")
  if (answer == ""):
    app.set("error", "Please select an animal.")
    return
  realAnswer = get_real_answer()
  animal = app.get("animal")
  progress[0] += 1
  if (answer == realAnswer):
    app.set("result", f"You were correct! The {animal} is a {realAnswer}!")
    progress[progress[0]] += 1
  else:
    app.set("result", f"You were incorrect. The {animal} is a {realAnswer}.")
    progress[progress[0]] += 2
  app.set("progress", f"{progress[0]}/10")
  app.show_screen("Result")

if __name__ == "__main__":
  here = os.path.dirname(os.path.abspath(__file__))
  os.chdir(here)
  app = App.from_file(
    os.path.join(here, "app.xml"),
    handlers={
      "new_animal": new_animal,
      "is_cat": is_cat,
      "is_dog": is_dog,
      "is_horse": is_horse,
      "is_pony": is_pony,
      "submit_answer": submit_answer,
    },
  )
  app.show_screen("Start")
  app.run()