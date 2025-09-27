import curses as c
import time as t
import queue

# Maze definition
maze = [
    ["#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#"],
    ["#","#"," ","#","#","#","#","#"," "," "," ","#"," "," ","#"," ","#","#"],
    ["#","#","O"," "," "," "," ","#"," ","#"," ","#"," "," "," "," "," ","#"],
    ["#","#"," ","#","#","#"," "," "," ","#"," "," "," "," "," "," "," ","#"],
    ["#","#"," "," ","#","#","#","#","#"," ","#"," ","#"," "," "," ","#","#"],
    ["#"," "," "," "," "," "," "," ","#"," ","#","#","#"," ","#"," ","#","#"],
    ["#"," ","#","#","#","#","#"," ","#"," "," ","#"," "," ","#","#"," ","#"],
    ["#"," "," ","#"," "," "," "," ","#","#","#"," ","#"," "," "," ","#","#"],
    ["#","#"," ","#"," "," ","#"," "," "," ","#","#","#"," ","#"," ","#","#"],
    ["#","#"," "," "," "," "," "," ","#"," "," ","#"," "," ","#"," "," ","#"],
    ["#","#"," ","#"," ","#"," ","#","#"," ","#"," ","#","#"," "," ","#","#"],
    ["#","#"," ","#"," "," ","X","#","#","#","#","#","#","#","#"," ","#","#"],
    ["#","#"," ","#","#","#"," "," "," "," ","#","#","#"," ","#"," ","#","#"],
    ["#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#","#"]
]

# Global variables
q = queue.Queue()
visited = set()
parent = {}

# Find start point
def start_finder():
    for i, row in enumerate(maze):
        for j, column in enumerate(row):
            if column == "O":
                return i, j

# Find end point
def end_finder():
    for i, row in enumerate(maze):
        for j, column in enumerate(row):
            if column == "X":
                return i, j

# Print maze
def print_maze(stdscr):
    stdscr.clear()
    c.init_pair(1, c.COLOR_RED, c.COLOR_BLACK)
    for i, row in enumerate(maze):
        for j, column in enumerate(row):
            stdscr.addstr(i, j, column, c.color_pair(1))
            stdscr.refresh()
            t.sleep(0.01)
        stdscr.addstr("\n")

# Print path progress
def print_path(stdscr, path):
    i, j = path
    stdscr.addstr(i, j, "$", c.color_pair(2))
    stdscr.refresh()
    t.sleep(0.4)

# Backtrack to show shortest path
def backtrack(stdscr, end):
    c.init_pair(4, c.COLOR_YELLOW, c.COLOR_BLACK)
    path = []
    current = end
    while current != start_finder():
        path.append(current)
        current = parent.get(current)
        if current is None:
            break
    path.reverse()
    for i, j in path:
        stdscr.addstr(i, j, "*", c.color_pair(4))
        stdscr.refresh()
        t.sleep(0.5)

# Find neighbors
def find_q(current_pos):
    j, i = current_pos
    directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]  # left, right, up, down
    for dj, di in directions:
        nj, ni = j + dj, i + di
        if 0 <= nj < len(maze) and 0 <= ni < len(maze[0]):
            if maze[nj][ni] != "#" and (nj, ni) not in visited:
                q.put((nj, ni))
                parent[(nj, ni)] = (j, i)
    return maze[j][i] == "X"

# Solver
def solver(start, end, stdscr):
    c.init_pair(2, c.COLOR_GREEN, c.COLOR_BLACK)
    c.init_pair(3, c.COLOR_BLUE, c.COLOR_BLACK)
    q.put(start)
    visited.add(start)
    while not q.empty():
        current_pos = q.get()
        if find_q(current_pos):
            x, y = current_pos
            stdscr.addstr(x, y, "X", c.color_pair(3))
            return x, y
        for neighbor in list(q.queue):
            if neighbor not in visited:
                print_path(stdscr, neighbor)
                visited.add(neighbor)
    return None

# Main screen
def screen(stdscr):
    print_maze(stdscr)
    start = start_finder()
    end = end_finder()
    x, y = solver(start, end, stdscr)
    backtrack(stdscr, (x, y))
    stdscr.addstr(len(maze), 0, "Path Found! Press any key to exit.")
    stdscr.getch()

# Run
if __name__ == "__main__":
    c.wrapper(screen)