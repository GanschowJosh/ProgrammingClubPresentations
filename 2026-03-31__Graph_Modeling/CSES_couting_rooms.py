# https://cses.fi/problemset/task/1192

n,m=map(int, input().split())

map_grid = []
for i in range(n):
  current_row=list(input())
  map_grid.append(current_row)

neighbors = [ 
  [-1,0],
  [0,-1],[0,1],
  [1,0]
]

num_rooms=0

for i in range(n):
  for j in range(m):
    if map_grid[i][j] != '.': continue
    map_grid[i][j]='X'
    num_rooms+=1
    q=[(i,j)]
    while q:
      ci,cj=q.pop(0)
      for di, dj in neighbors:
        ni,nj=ci+di,cj+dj
        if 0>ni or n<=ni or 0>nj or m<=nj: continue
        if map_grid[ni][nj] != '.': continue
        map_grid[ni][nj]='X'
        q.append((ni,nj))
print(num_rooms)
