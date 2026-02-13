import sys
sys.setrecursionlimit(10**6)
N, T, L = list(map(int, input().split()[:3]))
lPath = [-1 for _ in range(N)]
A = [[(0,-1) for _ in range(N)] for _ in range(N)]
spath = False

def crossMult(A1, A2):
    M = [[(0,-1) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            for k in range(N):
                (e1,t1) = A1[i][k]
                (e2,t2) = A2[k][j]
                (e,t) = M[i][j]
                if e1 != 0 and e2 != 0:
                    e += e1 * e2
                    if t1 != -1 and t2 != -1:
                        nt = max(t1,t2)
                    else:
                        nt = max(t1,t2)  
                    if e > 0:
                        if t == -1 or nt < t:
                            M[i][j] = (e,nt)
                elif e == 0:
                    M[i][j] = (e,-1)
    # print("M = ")
    # print(M[0])
    # print(M[1])
    # print(M[2])
    # print(M[3])
    return M


def calcNumPath(M, n):
    P = [[(1,0) if i == j else (0,-1) for i in range(N)] for j in range(N)]
    # print("M0 = ")
    # print(M[0])
    # print(M[1])
    # print(M[2])
    # print(M[3])
    while n > 0:
        if n%2 == 1:
            P = crossMult(P, M)

        M = crossMult(M,M)
        # print("M = ")
        # print(M[0])
        # print(M[1])
        # print(M[2])
        # print(M[3])
        n //= 2
    # print("P = ")
    # print(P[0])
    # print(P[1])
    # print(P[2])
    # print(P[3])
    return P

def getNumpath():

    M = calcNumPath(A, L)
    for i in range(N):
        (a,b) = M[0][i]
        if a != 0:
            lPath[i] = b

for i in range(T):
    u,v = (map(int, input().split()))
    u -= 1
    v -= 1
    A[u][v] = (1,i+1)
   
getNumpath()
print(*lPath)    
