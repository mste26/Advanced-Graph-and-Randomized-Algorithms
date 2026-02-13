from itertools import accumulate
import random
hMap = {}
N = int(input())
A = list(map(int, input().strip().split()))[:N]
rA = []
B = list(map(int, input().strip().split()))[:N]
rB = []
Q = int(input())

for x in range(N):
    hMap.setdefault(A[x], random.randint(0, 2147483647))
    hMap.setdefault(B[x], random.randint(0, 2147483647))

for x in range(N):
    rA.append(hMap[A[x]])
    rB.append(hMap[B[x]])

rA = list(accumulate(rA))
rB = list(accumulate(rB))

def getSum(arr, l, r):
    if l == 0: 
        return arr[r]
    else: 
        return arr[r] - arr[(l-1)]

for x in range(Q):
    l1,r1,l2,r2 = input().split()
    if (getSum(rA,(int(l1) - 1), (int(r1) - 1))) == (getSum(rB,(int(l2) - 1), (int(r2) - 1))):
        print("yes")
    else:
        print("no")
        
    