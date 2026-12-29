from collections import deque
n,m=map(int, input().split())

map_grid=[]
for i in range(n):
  map_grid.append(list(input()))

for i in range(n):
  for j in range(m):
    if map_grid[i][j]=='A': si,sj=i,j
    if map_grid[i][j]=='B': ei,ej=i,j

def print_path(i,j,move):
  path=[]
  curr=move[i][j]
  while curr!='S':
    #print(curr)
    path.append(curr)
    if curr=='U': i+=1
    if curr=='D': i-=1
    if curr=='R': j-=1
    if curr=='L': j+=1
    curr=move[i][j]
  path.reverse()
  print("YES")
  print(len(path))
  for char in path:
    print(char,end="")
  print()

move=[[None]*m for _ in range(n)]
start_state=(si,sj)
move[si][sj]='S'
q=deque([start_state])
neighbors=[
  [-1,0],
  [0,-1],[0,1],
  [1,0]
]
while q:
  ci,cj=q.popleft()
  if ci==ei and cj==ej:
    print_path(ci,cj,move)
    break
  for di,dj in neighbors:
    ni,nj=ci+di,cj+dj
    if 0>ni or n<=ni or 0>nj or m<=nj: continue
    if move[ni][nj] is not None: continue
    if map_grid[ni][nj]=='#': continue

    if di==1:
      move[ni][nj]='D'
    if di==-1:
      move[ni][nj]='U'
    if dj==1:
      move[ni][nj]='R'
    if dj==-1:
      move[ni][nj]='L'
    q.append((ni,nj))
else:
  print("NO")