import turtle as t
import random
t.setup(300, 500)
t.tracer(0, 0)
t.penup()
piece="l"
timer=4


grid=[]
for x in range(10):
    for y in range(20):
        grid.append({
            "x":-100+(x*20),
            "y":-200+(y*20),
            "f":0,
            "a":0
        })

def rect():
    t.pendown()
    for x in range(4):
        t.forward(20)
        t.right(90)
    t.penup()

for i in grid:
    if i["x"]==0 and i["y"]==160:  # Set starting position
        i["a"]="1"


def randpiece():
    global piece, grid
    l=0
    while l==0:
        x=random.randint(1,7)
        if x==1:
            piece="l"
            l=1
        
        if x==2:
            piece="j"
            l=1
        '''
        if x==3:
            piece="s"
            l=1
        if x==4:
            piece="z"
            l=1
        if x==5:
            piece="i"
            l=1
        if x==6:
            piece="o"
            l=1
        '''
        if x==7:
            piece="t"
            l=1


def pieces():
    global grid, timer

    if timer != 0:
        timer-=1
    if piece=="t":
        restart=0
        if timer <=0:
            timer=4
            # Only clear the moving piece's f, not all f
            for i in grid:
                if i["a"]=="1":
                    i["f"]=0
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=0
                    for p in grid:
                        if i["x"]==p["x"]+20 and i["y"]==p["y"]:
                            p["f"]=0
                    for u in grid:
                        if i["x"]==u["x"]-20 and i["y"]==u["y"]:
                            u["f"]=0
            for i in grid:
                if i["a"]=="1":
                    i["a"]="0"
                    cm=1
                    for x in grid:
                        if (i["y"]-40 == x["y"] and x["f"]==1 and i["x"] == x["x"])or i["y"]-40<-200:
                            cm=0
                    if cm==1:
                        for u in grid:
                            if i["y"]-20==u["y"] and i["x"]==u["x"]:
                                u["a"]="1"
                    else:
                        i["a"]="0"
                        # Set the current piece as permanent on the ground
                        i["f"]=1
                        for o in grid:
                            if i["x"]==o["x"] and i["y"]==o["y"]+20:
                                o["f"]=1
                        for p in grid:
                            if i["x"]==p["x"]+20 and i["y"]==p["y"]:
                                p["f"]=1
                        for u in grid:
                            if i["x"]==u["x"]-20 and i["y"]==u["y"]:
                                u["f"]=1
                        # Spawn new piece
                        for new_i in grid:
                            if new_i["x"]==0 and new_i["y"]==160:
                                new_i["a"]="1"
                        randpiece()
                        restart=1
        
        if restart==0:
            for i in grid:
                if i["a"]=="1":
                    i["f"]=1
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=1
                    for p in grid:
                        if i["x"]==p["x"]+20 and i["y"]==p["y"]:
                            p["f"]=1
                    for u in grid:
                        if i["x"]==u["x"]-20 and i["y"]==u["y"]:
                            u["f"]=1


                    
    if piece=="l":
        restart=0
        if timer <=0:
            timer=4
            # Only clear the moving piece's f, not all f
            for i in grid:
                if i["a"]=="1":
                    i["f"]=0
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=0
                    for p in grid:
                        if i["x"]==p["x"] and i["y"]==p["y"]+40:
                            p["f"]=0
                    for u in grid:
                        if i["x"]==u["x"]-20 and i["y"]==u["y"]+40:
                            u["f"]=0
            for i in grid:
                if i["a"]=="1":
                    i["a"]="0"
                    cm=1
                    for x in grid:
                        if (i["y"]-60 == x["y"] and x["f"]==1 and i["x"] == x["x"])or i["y"]-60<-200:
                            cm=0
                    if cm==1:
                        for u in grid:
                            if i["y"]-20==u["y"] and i["x"]==u["x"]:
                                u["a"]="1"
                    else:
                        i["a"]="0"
                        # Set the current piece as permanent on the ground
                        i["f"]=1
                        for o in grid:
                            if i["x"]==o["x"] and i["y"]==o["y"]+20:
                                o["f"]=1
                        for p in grid:
                            if i["x"]==p["x"] and i["y"]==p["y"]+40:
                                p["f"]=1
                        for u in grid:
                            if i["x"]==u["x"]-20 and i["y"]==u["y"]+40:
                                u["f"]=1
                        # Spawn new piece
                        for new_i in grid:
                            if new_i["x"]==0 and new_i["y"]==160:
                                new_i["a"]="1"
                        randpiece()
                        restart=1
        
        if restart==0:
            for i in grid:
                if i["a"]=="1":
                    i["f"]=1
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=1
                    for p in grid:
                        if i["x"]==p["x"] and i["y"]==p["y"]+40:
                            p["f"]=1
                    for u in grid:
                        if i["x"]==u["x"]-20 and i["y"]==u["y"]+40:
                            u["f"]=1


    if piece=="j":
        restart=0
        if timer <=0:
            timer=4
            # Only clear the moving piece's f, not all f
            for i in grid:
                if i["a"]=="1":
                    i["f"]=0
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=0
                    for p in grid:
                        if i["x"]==p["x"] and i["y"]==p["y"]+40:
                            p["f"]=0
                    for u in grid:
                        if i["x"]==u["x"]+20 and i["y"]==u["y"]+40:
                            u["f"]=0
            for i in grid:
                if i["a"]=="1":
                    i["a"]="0"
                    cm=1
                    for x in grid:
                        if (i["y"]-60 == x["y"] and x["f"]==1 and i["x"] == x["x"])or i["y"]-60<-200:
                            cm=0
                    if cm==1:
                        for u in grid:
                            if i["y"]-20==u["y"] and i["x"]==u["x"]:
                                u["a"]="1"
                    else:
                        i["a"]="0"
                        # Set the current piece as permanent on the ground
                        i["f"]=1
                        for o in grid:
                            if i["x"]==o["x"] and i["y"]==o["y"]+20:
                                o["f"]=1
                        for p in grid:
                            if i["x"]==p["x"] and i["y"]==p["y"]+40:
                                p["f"]=1
                        for u in grid:
                            if i["x"]==u["x"]+20 and i["y"]==u["y"]+40:
                                u["f"]=1
                        # Spawn new piece
                        for new_i in grid:
                            if new_i["x"]==0 and new_i["y"]==160:
                                new_i["a"]="1"
                        randpiece()
                        restart=1
        
        if restart==0:
            for i in grid:
                if i["a"]=="1":
                    i["f"]=1
                    for o in grid:
                        if i["x"]==o["x"] and i["y"]==o["y"]+20:
                            o["f"]=1
                    for p in grid:
                        if i["x"]==p["x"] and i["y"]==p["y"]+40:
                            p["f"]=1
                    for u in grid:
                        if i["x"]==u["x"]+20 and i["y"]==u["y"]+40:
                            u["f"]=1
def rendergrid():
    global grid
    for i in grid:
        t.goto(i["x"], i["y"])
        if i["f"]==1:
            t.begin_fill()
            rect()
            t.end_fill()
        else:
            rect()

def down():
    global timer
    timer=0

def right():
    global grid
    for i in grid:
        if i["a"]=="1":
            for o in grid:
                if o["x"]==i["x"]-20:
                    i["a"]=0
                    o["a"]=1
                    if piece=="l":
                        for i2 in grid:
                            if i2["a"]=="1":
                                i2["f"]=0
                                for o in grid:
                                    if i2["x"]==o["x"] and i2["y"]==o["y"]+20:
                                        o["f"]=0
                                for p in grid:
                                    if i2["x"]==p["x"] and i2["y"]==p["y"]+40:
                                        p["f"]=0
                                for u in grid:
                                    if i2["x"]==u["x"]-20 and i2["y"]==u["y"]+40:
                                        u["f"]=0
                        for i3 in grid:
                            if i["a"]=="1":
                                i["f"]=1
                                for o in grid:
                                    if i3["x"]==o["x"] and i3["y"]==o["y"]+20:
                                        o["f"]=1
                                for p in grid:
                                    if i3["x"]==p["x"] and i3["y"]==p["y"]+40:
                                        p["f"]=1
                                for u in grid:
                                    if i3["x"]==u["x"]+20 and i3["y"]==u["y"]+40:
                                        u["f"]=1
t.onkey(down, "s")
t.onkey(right, "d")
t.listen()
def mainloop():
    t.clear()
    rendergrid()
    pieces()
    t.update()
    t.ontimer(mainloop,100)
mainloop()
t.mainloop()