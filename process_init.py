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
from module_info import *
import os

print("Initializing...")

try:
  os.remove(export_dir + 'tag_uses.txt')
except:
  a = []
try:
  os.remove(export_dir + 'quick_strings.txt')
except:
  a = []
