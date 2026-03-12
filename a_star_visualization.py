import heapq
import matplotlib.pyplot as plt
import numpy as np

def heuristic(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def reconstruct_path(came_from, current):
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]

def draw_grid(grid, current, open_set, closed_set, came_from, start, goal, pause_time=0.5, clear=True):
    rows, cols = len(grid), len(grid[0])
    color_grid = np.full((rows, cols, 3), 1.0)
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 1:
                color_grid[i, j] = [0.0, 0.0, 0.0]
    for node in closed_set:
        color_grid[node[0], node[1]] = [0.8, 0.8, 0.8]
    for f_score, cost, node in open_set:
        color_grid[node[0], node[1]] = [0.6, 1.0, 0.6]
    if current:
        color_grid[current[0], current[1]] = [0.2, 0.2, 1.0]
    if current in came_from or current == start:
        path = reconstruct_path(came_from, current)
        for node in path:
            color_grid[node[0], node[1]] = [1.0, 0.5, 0.5]
    color_grid[start[0], start[1]] = [1.0, 1.0, 0.0]
    color_grid[goal[0], goal[1]] = [1.0, 0.0, 1.0]
    plt.imshow(color_grid, interpolation='none')
    plt.title(f"Current: {current} | Open set: {len(open_set)}")
    plt.pause(pause_time)
    if clear:
        plt.clf()

def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    open_set = []
    heapq.heappush(open_set, (heuristic(start, goal), 0, start))
    came_from = {}
    g_score = {start: 0}
    closed_set = set()
    
    plt.figure(figsize=(8, 8))
    plt.ion()
    
    while open_set:
        f, current_cost, current = heapq.heappop(open_set)
        closed_set.add(current)
        draw_grid(grid, current, open_set, closed_set, came_from, start, goal, pause_time=0.5)
        
        if current == goal:
            path = reconstruct_path(came_from, current)
            draw_grid(grid, current, open_set, closed_set, came_from, start, goal, pause_time=0.5, clear=False)
            plt.ioff()
            plt.show()
            return path
        
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            neighbor = (current[0] + dx, current[1] + dy)
            if 0 <= neighbor[0] < rows and 0 <= neighbor[1] < cols and grid[neighbor[0]][neighbor[1]] == 0:
                tentative_g = g_score[current] + 1
                if neighbor not in g_score or tentative_g < g_score[neighbor]:
                    came_from[neighbor] = current
                    g_score[neighbor] = tentative_g
                    f_score = tentative_g + heuristic(neighbor, goal)
                    heapq.heappush(open_set, (f_score, tentative_g, neighbor))
                    
    plt.ioff()
    plt.show()
    return None

if __name__ == "__main__":
    grid = [
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,1,1,0,1,1,1,0,1,1,1,0,1,1,0],
        [0,0,0,0,0,0,1,0,0,0,1,0,0,0,0],
        [0,1,1,1,1,0,1,1,1,0,1,1,1,1,0],
        [0,0,0,0,1,0,0,0,1,0,0,0,1,0,0],
        [1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
        [0,1,1,1,1,1,1,0,1,1,1,1,1,1,0],
        [0,0,0,0,0,0,1,0,0,0,1,0,0,0,0],
        [0,1,1,1,1,0,1,1,1,0,1,1,1,1,0],
        [0,0,0,0,1,0,0,0,1,0,0,0,1,0,0],
        [1,1,1,0,1,1,1,0,1,1,1,0,1,1,1],
        [0,0,0,0,0,0,1,0,0,0,1,0,0,0,0],
        [0,1,1,0,1,1,1,0,1,1,1,0,1,1,0],
        [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    ]
    start = (0, 0)
    goal = (14, 14)

    path = astar(grid, start, goal)
    if path:
        print("Path found:")
        print(path)
    else:
        print("No path found!")
