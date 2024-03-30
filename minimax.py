
import power
from pow import *

import movegen1 as movegen
import cell

from pos2rc import *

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

data.node=0                     # ennyi állást értékelt ki
data.xbest=None                 # minimax futása után a legjobb lépés
data.treshold=0                 # ha megközelíti a nyerést, nem keres mégjobbat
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
    candidates=None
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
        movegen.movegen(10)
        vopt=posvalue()
        bestline=[]             ### ez refes!???
        return vopt

    candidates=movegen.movegen(width[depth-1]) 
    vopt=movegen.posvalue()
    data.xbest=candidates[0][0]
    
    
    print( candidates )
    prnbest()
    
    return 


#-----------------------------------------------------------------------------------------
def prnbest(): 
    print( "turn=" + ("black" if (cell.getmovecount()&1)==0 else "white") )
    print( "oppo=" + ("black" if (cell.getmovecount()&1)!=0 else "white") )
    for x,v in enumerate(movegen.data.best):
        print(x, pos2rc(v[0]), v)


#-----------------------------------------------------------------------------------------

    