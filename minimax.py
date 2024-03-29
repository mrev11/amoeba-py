
import power
from pow import *
from movegen1 import *

#-----------------------------------------------------------------------------------------
def data():
    d=dir(data)
    a=[]
    for v in d:
        if( v.startswith("__") ):
            continue
        a.append(v)
    a.sort()
    print("----------")
    for v in a:
        print(v,":",getattr(data,v))
    print("----------")

data.node=None                  # ennyi állást értékelt ki
data.xbest=None                 # minimax futása után a legjobb lépés
data.treshold=None              # ha megközelíti a nyerést, nem keres mégjobbat
data.movestack=None             # csak debug


#-----------------------------------------------------------------------------------------
def node():
    return data.node


#-----------------------------------------------------------------------------------------
def xbest():
    return data.xbest


#-----------------------------------------------------------------------------------------
def minimax(depth,alfa,beta,bestline,forced_count):
    #print(depth,alfa,beta,bestline,forced_count)

    width=power.width()
    ilevel=1
    candidate_move=None
    n=None
    x=None
    xopt=None
    vopt=None
    bestline1=[]
    
    if(depth==0):
        data.node=0
        data.xbest=None
    
    data.node+=1
    depth+=1
    
    if( depth>len(width) ):
        movegen(10)
        vopt=posvalue()
        bestline=[]             ### ez refes!???
        return vopt

    candidate_move=movegen(width[depth-1])

    print("HOPP")
    data()    

    return 0







#-----------------------------------------------------------------------------------------

    