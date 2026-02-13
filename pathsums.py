n = int(input())
v = [(0,-1,-1)] * n
for i in range(n):
    c,l,r = list(map(int, input().split()[:3]))
    v[i] = (c,l,r)
k = int(input())
# n = 7
# v = [(6,1,2), (2,3,4), (7,5,6), (5,-1,-1), (3,-1,-1), (4,-1,-1), (1,-1,-1)]
# k = 11

cnt = [0]

def recTree(node, pred):
    if node == -1:
        return
    
    c,l,r = v[node]
    pred.append(c)

    sum = 0
    for i in reversed(pred):
        sum += i
        if sum == k:
            cnt[0] += 1

    recTree(l,pred.copy())
    recTree(r,pred.copy())
    
    

recTree(0, [])
print(cnt[0])

