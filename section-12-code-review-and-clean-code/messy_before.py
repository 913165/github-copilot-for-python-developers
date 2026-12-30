import os
import json, sys
from math import *

def Area( w,h ):
    result=w*h
    l = 5
    return result
def is_big(room):
  if room["area"]==None: return False
  if room["area"] > 30 : return True
  else: return False

rooms = [{"name":'kitchen',"area":Area(4,3)},{"name":"living room","area":Area( 6,7 )}]
for r in rooms:
    print(r["name"],is_big(r), sqrt(r["area"]))
