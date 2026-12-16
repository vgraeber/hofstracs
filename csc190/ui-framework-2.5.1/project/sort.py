import os
import functools
import locale

here = os.path.dirname(os.path.abspath(__file__))
os.chdir(here)

fname = "rabbits.txt"

os.path.join(here, fname)

temp = open(fname, 'r')
f = temp.read()
flist = f.split('\n')
locale.setlocale(locale.LC_ALL, 'en_US.UTF-8')
flist.sort(key=functools.cmp_to_key(locale.strcoll))
temp.close()
alphlist = '\n'.join(flist)
temp = open(fname, 'w')
temp.write(alphlist)
temp.close()