import sys
sys.setrecursionlimit(1000001)
nnode = int(input())
cost = list(map(int, input().split()[:nnode]))
nedge = int(input())

G = [[] for _ in range(nnode)]
Gt = [[] for _ in range(nnode)]  
for _ in range(nedge):
     a,b = map(int, input().split())
     G[a].append(b)
     Gt[b].append(a)

def dfs(G, node, vis, Q=None):
     vis[node] = True
     for i in G[node]:
          if not vis[i]:
               dfs(G, i, vis, Q)

     if Q is not None:
          Q.append(node)

tposOrder = []
vis = [False] * nnode
for i in range(nnode):
     if not vis[i]:
          dfs(G, i, vis, tposOrder)    

vis = [False] * nnode
F = []

while tposOrder:
     i = tposOrder.pop()
     if not vis[i]:
          newNode = []
          dfs(Gt, i, vis, newNode)
          F.append(newNode)

total = sum(min(cost[i] for i in j) for j in F if j) if F else 0
print(total)

