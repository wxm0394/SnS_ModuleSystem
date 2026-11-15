# -*- coding: utf-8 -*-
import string, types
string.lowercase = string.ascii_lowercase
string.lower = lambda s: s.lower()
string.upper = lambda s: s.upper()
string.replace = lambda s, old, new, *a: s.replace(old, new, *a)
string.find = lambda s, sub, *a: s.find(sub, *a)
string.split = lambda s, sep=None, *a: s.split(sep, *a)
lower = string.lower
upper = string.upper
replace = string.replace
find = string.find
split = string.split
file = open("module_scripts.py","r")
lines = file.readlines()
file.close()

file = open("module_scripts.py","w")

level = 0
for line in lines:
  line = line.strip()
  acceptableindex = line.find("#")
  if (acceptableindex == -1):
      acceptableindex = len(line)
  level -= line.count("try_end", 0, acceptableindex)
  level -= line.count("end_try", 0, acceptableindex)
  level -= line.count("else_try", 0, acceptableindex)
  newlevel = level
  level_positive_change = 0
  newlevel += line.count("else_try", 0, acceptableindex)
  newlevel += line.count("(", 0, acceptableindex)
  newlevel += line.count("[", 0, acceptableindex)
  newlevel += line.count("try_begin", 0, acceptableindex)
  newlevel += line.count("try_for", 0, acceptableindex)
  level_positive_change = newlevel - level
  newlevel -= line.count(")", 0, acceptableindex)
  newlevel -= line.count("]", 0, acceptableindex)
  if (level_positive_change == 0):
    level = newlevel
  for i in range(level):
    file.write("  ")
  level = newlevel
  file.write("%s\n"%line)
file.close()
