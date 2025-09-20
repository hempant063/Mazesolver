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
    
def print_path(stdscr,a,b,red):
    stdscr.addstr(b,a,"O",red)
    stdscr.refresh()
    t.sleep(0.5)

def screen(stdscr): 
    print_maze(maze,stdscr)
    start="O"
    end="X"
    solver(start,end,stdscr)
    stdscr.getch()
    
if __name__=="__main__":
    c.wrapper(screen)