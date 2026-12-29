from collections import deque
class Solution:
  def shortestPathAllKeys(self, grid):
    n,m=len(grid),len(grid[0])
    alphabet="abcdefghijklmnopqrstuvwxyz"

    neighbors = [
      [-1,0],
      [0,-1],[0,1],
      [1,0]
    ]
    num_keys=0
    for i in range(n):
      for j in range(m):
        if grid[i][j] in alphabet: num_keys+=1
        if grid[i][j] == '@': si,sj=i,j
    
    #current i, curr j, keys_found, distance
    start_state=(si,sj,"",0)
    q=deque([start_state])
    seen=set()
    seen.add((si,sj,""))
    
    while q:
      ci,cj,keys_found,dist=q.popleft()
      if len(keys_found)==num_keys: return dist
      for di,dj in neighbors:
        ni,nj=di+ci,dj+cj
        if 0>ni or n<=ni or 0>nj or m<=nj: continue
        current_cell=grid[ni][nj]
        if current_cell=='#': continue
        if current_cell in alphabet.upper():
          if current_cell.lower() not in keys_found: continue
        new_keys_found=keys_found
        if current_cell in alphabet:
          if current_cell not in keys_found:
            new_keys_found = keys_found + current_cell
        next_state=(ni,nj,new_keys_found,dist+1)
        sstate=(ni,nj,new_keys_found)
        if sstate in seen: continue
        seen.add(sstate)
        q.append(next_state)
    else:
      return -1

sol=Solution()
print(sol.shortestPathAllKeys(grid=["@.a..","###.#","b.A.B"]))
print(sol.shortestPathAllKeys(grid=["@..aA","..B#.","....b"]))