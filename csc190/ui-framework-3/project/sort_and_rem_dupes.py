import os
import functools
import locale

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)

fnames = ["cats.txt", "chickens.txt", "cows.txt", "dogs.txt", "donkeys.txt", "ducks.txt", "horsesandponies.txt", "pigs.txt", "rabbits.txt"]

for fname in fnames:
  os.path.join(here, fname)
  temp = open(fname, 'r')
  f = temp.read()
  temp.close()
  f += '\n'
  temp = open("all.txt", 'a')
  temp.write(f)
  temp.close()

temp = open("all.txt", 'r')
f = temp.read()
flist = f.split('\n')
locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
flist.sort(key=functools.cmp_to_key(locale.strcoll))
temp.close()
temp = open("all.txt", 'w')
alphlist = '\n'.join(flist)
temp.write(alphlist)
temp.close()