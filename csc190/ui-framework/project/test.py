import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
]
fname = "pony.txt"

temp = open(fname, 'r')
dogs = temp.read()
dogslist = dogs.split('\n')
dogslist = sorted(dogslist, key=functools.cmp_to_key(locale.strcoll))
temp.close()
alphlist = '\n'.join(dogslist)
temp = open(fname, 'w')
temp.write(alphlist)
temp.close()
print(alphlist)