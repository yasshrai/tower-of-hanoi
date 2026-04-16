#https://github.com/yasshrai/tower-of-hanoi

import turtle

rods = {"A":[],"B":[],"C":[]}
rodsCoordinateX = {"A": -300, "B": 0, "C": 300}
numberOfBlock = 4
spaceBetweenBlocks = 30

# recurrsive algorithm to solve tower of hanoi problem, print transfers and update rods  
def towerofHanoi(n:int,source:str,auxiliary:str,destination:str)->None:
    if n == 1:
        print(n ,"is transferred from " + source +  " to " + destination)
        disk = rods[source].pop()
        rods[destination].append(disk)
        disk.goto(rodsCoordinateX[destination],len(rods[destination]) * spaceBetweenBlocks)
        return
    
    towerofHanoi(n-1,source,destination,auxiliary)
    print(n ,"is transferred from " + source + " to " + destination) 
    
    disk = rods[source].pop()
    rods[destination].append(disk)
    disk.goto(rodsCoordinateX[destination],len(rods[destination]) * spaceBetweenBlocks)
    
    towerofHanoi(n-1,auxiliary,source,destination)


# setup turtle screen with  source rod fill with blocks
def setup():
    for i in range(numberOfBlock,0,-1):
        disk = turtle.Turtle(shape="square")
        disk.shapesize(1,i*2)
        rods["A"].append(disk)
        disk.penup()
        disk.goto(rodsCoordinateX["A"],len(rods["A"]) * spaceBetweenBlocks)


setup()
towerofHanoi(numberOfBlock,"A","B","C")

turtle.done()