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
from process_common import *
from process_operations import *


print("Checking global variable usages...")
variable_uses = []
variables = load_variables(export_dir,variable_uses)
i = 0
while (i < len(variables)):
  if (variable_uses[i] == 0):
    print("WARNING: Global variable never used: " + variables[i])
  i = i + 1
