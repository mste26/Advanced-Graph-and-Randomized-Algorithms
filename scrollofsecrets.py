import random
from random import sample
a, b, c = input().split()
n = int(a)
start = int(b)
x = int(c)

prev_i = start
i = start
next_i = start
value_i = -1
currV = -1

for i in random.sample(range(1,n), n - 1): 
    print('?', i, flush=True)
    value_i, next_i = input().split()
    if int(value_i) > x:
        break
    prev_i = i
    
for q in range(99999):
    print('?', next_i, flush=True)
    value_i, next_i = input().split()
    if int(value_i) > x and (currV == -1 or currV > int(value_i)):
      currV = int(value_i)

        

print("!", currV, flush=True)

