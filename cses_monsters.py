from collections import deque
n,m=map(int, input().split())
grid=[]
for _ in range(n):
  grid.append(input())

neighbors=[
  [-1,0],
  [0,-1],[0,1],
  [1,0]
]

monsters=[]
for i in range(n):
  for j in range(m):
    if grid[i][j]=='M': monsters.append((i,j))
    if grid[i][j]=='A': si,sj=i,j
  
if si==0 or si==n-1 or sj== 0 or sj==m-1: 
  print("YES")
  print(0)
  exit()

monster_grid=[[None]*m for _ in range(n)]
q = deque()
for mi,mj in monsters:
  q.append((mi,mj,0))
  monster_grid[mi][mj]=0

while q:
  ci,cj,distance=q.popleft()
  # print(ci,cj,distance)
  for di,dj in neighbors:
    ni,nj=di+ci,dj+cj
    if 0>ni or n<=ni or 0>nj or m<=nj: continue
    if monster_grid[ni][nj] is not None: continue
    if grid[ni][nj]=='#':continue
    monster_grid[ni][nj]=distance+1
    q.append((ni,nj,distance+1))

move=[[None]*m for _ in range(n)]
move[si][sj]='S'
q=deque([(si,sj,0)])

def print_path(ni,nj,move):
  path=[]
  if ni<0: ni+=1
  if ni>=n: ni-=1
  if nj<0: nj+=1
  if nj>=m: nj-=1
  curr=move[ni][nj]
  while curr!='S':
    path.append(curr)
    if curr=='D': ni-=1
    if curr=='U': ni+=1
    if curr=='R': nj-=1
    if curr=='L': nj+=1
    curr=move[ni][nj]
  path.reverse()
  print("YES")
  print(len(path))
  for c in path:
    print(c,end="")
  print()

while q:
  ci,cj,distance=q.popleft()
  for di,dj in neighbors:
    ni,nj=di+ci,dj+cj
    if 0>ni or n<=ni or 0>nj or m<=nj: 
      print_path(ni,nj,move)
      exit()
    if grid[ni][nj]=='#': continue
    if monster_grid[ni][nj] is not None and monster_grid[ni][nj]<=distance+1: continue
    if move[ni][nj] is not None: continue
    if ni>ci: move[ni][nj]='D'
    elif ni==ci:
      if nj>cj: move[ni][nj]='R'
      if nj<cj: move[ni][nj]='L'
    else: move[ni][nj]='U'
    q.append((ni,nj,distance+1))
else:
  print("NO")
