import curses as c
import time as t
import queue

maze=[
    ["#","#","#","#","#","#","#","#","#","#","#"],
    ["#","#"," ","#","#","#","#","#"," "," ","#"],
    ["#","#"," "," "," "," "," ","#"," ","#","#"],
    ["#","#"," ","#","#","#"," "," "," ","#","#"],
    ["#","#"," "," ","#","#","#","#","#"," ","#"],
    ["#"," "," ","O"," "," "," "," ","#"," ","#"],
    ["#"," ","#","#","#","#","#"," ","#"," ","#"],
    ["#"," "," ","#"," "," "," "," ","#","#","#"],
    ["#","#"," ","#"," "," ","#"," "," "," ","#"],
    ["#","#"," "," "," "," "," "," ","#"," ","#"],
    ["#","#","#","#","#","#","#","#","#","X","#"]
]
q=queue.Queue()
visited=[]

def print_maze(stdscr):
    stdscr.clear()
    c.init_pair(1,c.COLOR_RED,c.COLOR_BLACK)
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            stdscr.addstr(j,i,column,c.color_pair(1))
            stdscr.refresh()
            t.sleep(0.01)
        stdscr.addstr("\n")

def start_finder():
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            if column=="O":
                return i,j

def find_q(current_pos):
    j,i=current_pos
    if j>0 and maze[j-1][i]!="#" and (maze[j-1][i] in visited()==False): #left
        q.put((j-1,i))
    if j<len(maze[0])-1 and maze[j+1][i]!="#" and (maze[j+1][i]!="#" in visited()==False):    #right
        q.put((j+1,i))
    if i>0 and maze[j][i+1]!="#" and (maze[j][i+1]!="#" in visited()==False): #up
        q.put((j,i+1))
    if i<len(maze) and maze[j][i-1]!="#" and (maze[j][i-1]!="#" in visited()==False):
        q.put((j,i-1))
    if maze[j][i]=="X":
        return "X"
    return None

def solver(start,end,stdscr):
    c.init_pair(1,c.COLOR_GREEN,c.COLOR_BLACK)
    c.init_pair(2,c.COLOR_RED,c.COLOR_BLACK)
    q.put(start_finder())
    current_poss=[]
    current_poss.append(start_finder())
    flag=True
    while flag==True:
        for current_pos in current_poss:
            ret=find_q(current_pos)
            if ret=="X":
                flag=False
            else:
                while q.empty()!=True:
                    neighbor=q.get()
                    print_path(stdscr,neighbor)
                    current_poss.append(neighbor)
        
def print_path(stdscr,path):
    i,j=path
    stdscr.addstr(i,j,"$",c.color_pair(2))
    stdscr.refresh()

def screen(stdscr): 
    print_maze(stdscr)
    start="O"
    end="X"
    x,y=solver(start,end,stdscr)
    stdscr.addstr(x,y,"Found")
    stdscr.getch()
    
if __name__=="__main__":
    c.wrapper(screen)