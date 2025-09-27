#importing required modules
import curses as c
import time as t
import queue

#printing the maze/boundries
def print_maze(stdscr):
    stdscr.clear()
    c.init_pair(1,c.COLOR_RED,c.COLOR_BLACK)
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            stdscr.addstr(i,j,column,c.color_pair(1))
            stdscr.refresh()
            t.sleep(0.01)
        stdscr.addstr("\n")

#module to find the starting point
def start_finder():
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            if column=="O":
                return i,j

#madule to find the ending point
def end_finder():
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            if column=="X":
                return i,j

#module to find neighbors of current position
def find_q(current_pos):
    j,i=current_pos
    if j>0 and maze[j-1][i]!="#" and ((maze[j-1][i] in visited)==False): #left
        q.put((j-1,i))
    if j<len(maze[0])-1 and maze[j+1][i]!="#" and ((maze[j+1][i]!="#" in visited)==False):    #right
        q.put((j+1,i))
    if i>0 and maze[j][i+1]!="#" and ((maze[j][i+1]!="#" in visited)==False): #up
        q.put((j,i+1))
    if i<len(maze) and maze[j][i-1]!="#" and ((maze[j][i-1]!="#" in visited)==False):
        q.put((j,i-1))
    if maze[j][i]=="X":
        return "X"
    else:   
        return None

#main solving algorithm
def solver(start,end,stdscr):
    c.init_pair(1,c.COLOR_GREEN,c.COLOR_BLACK)
    c.init_pair(2,c.COLOR_RED,c.COLOR_BLACK)
    c.init_pair(3,c.COLOR_BLUE,c.COLOR_BLACK)
    q.put(start_finder())
    current_poss=set()
    temp_poss=[]
    current_poss.add(start_finder())
    temp_poss.append(start_finder())
    flag=True
    while flag==True:
        current_poss=temp_poss
        for current_pos in current_poss:
            ret=find_q(current_pos)
            if ret=="X":
                i,j=current_pos
                stdscr.addstr(i,j,"X",c.color_pair(3))
                flag=False
                x,y=current_pos
                break
            else:
                while q.empty()!=True:
                    neighbor=q.get()
                    if neighbor in st_point:
                        continue
                    if (neighbor in visited)!=True:
                        print_path(stdscr,neighbor)
                    visited.add(neighbor)
                    temp_poss.append(neighbor)
    return x,y

#showing the progress of algorithm      
def print_path(stdscr,path):
    i,j=path
    stdscr.addstr(i,j,"$",c.color_pair(2))
    stdscr.refresh()
    t.sleep(0.2)

#showing only the shortest route
def backtrack():
    pass

#showing the clear screen using curses
def screen(stdscr): 
    print_maze(stdscr)
    start="O"
    end="X"
    x,y=solver(start,end,stdscr)
    stdscr.addstr("Found")
    stdscr.getch()
    
#initializing global variables
maze=[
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
q=queue.Queue()
visited=set()
st_point=[(start_finder())]
ed_point=[(end_finder())]

#using dunder method 
if __name__=="__main__":
    c.wrapper(screen)