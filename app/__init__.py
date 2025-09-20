import curses as c
import time as t
import queue

maze=[
    ["#","#","O","#","#","#","#","#","#","#","#"],
    ["#","#"," ","#","#","#","#","#"," "," ","#"],
    ["#","#"," "," "," "," "," ","#"," ","#","#"],
    ["#","#"," ","#","#","#"," "," "," ","#","#"],
    ["#","#"," "," ","#","#","#","#","#"," ","#"],
    ["#"," "," "," "," "," "," "," ","#"," ","#"],
    ["#"," ","#","#","#","#","#"," ","#"," ","#"],
    ["#"," "," ","#"," "," "," "," ","#","#","#"],
    ["#","#"," ","#"," "," ","#"," "," "," ","#"],
    ["#","#"," "," "," "," "," "," ","#"," ","#"],
    ["#","#","#","#","#","#","#","#","#","X","#"]
]



def print_maze(maze,stdscr):
    stdscr.clear()
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            stdscr.addstr(column)
            t.sleep(0.01)
            stdscr.refresh()
        stdscr.addstr("\n")


def start_finder():
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            if column=="O":
                return i,j

def solver(start,end,stdscr):
    c.init_pair(1,c.COLOR_GREEN,c.COLOR_BLACK)
    c.init_pair(2,c.COLOR_RED,c.COLOR_BLACK)
    green=c.color_pair(1)
    red=c.color_pair(2)
    y,x=start_finder()
    neighbor=queue.Queue()
    for i,row in enumerate(maze):
        for j,column in enumerate(row):
            if j>0: #left
                neighbor.put((j-1,i))
            if j<len(row):  #right
                neighbor.put((j+1,i))
            if i>0: #up
                neighbor.put((j,i-1))
            if i<len(maze): #down
                neighbor.put((j,i+1))

    
    # visited=[]
    while neighbor.empty()!=True:
        tup=neighbor.get()
        a,b=tup
        stdscr.addstr(0,0,str(tup))
        if maze[a][b]=="#":
            continue
        if maze[a][b]=="O":
            continue
        # if maze[a][b] in visited:
        #     continue
        if maze[a][b]=="X":
            stdscr.addstr("Y")
            break
        # visited.add(maze[a][b])
        print_path(stdscr,a,b,red)


def print_path(stdscr,a,b,red):
    stdscr.addstr(b,a,"0",red)
    stdscr.refresh()
    t.sleep(0.8)


def screen(stdscr):
    
    print_maze(maze,stdscr)
    start="O"
    end="X"
    solver(start,end,stdscr)
    stdscr.getch()
    

if __name__=="__main__":
    c.wrapper(screen)