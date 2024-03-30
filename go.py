
from gtk_proxy import gtk


import time

from pvalue     import *
from pos2rc     import *

from draw       import stabilize
from draw       import drawcell
from draw       import drawtop


from cell       import topcell
from cell       import getmovecount
from cell       import turn
from cell       import forw


from minimax    import minimax
from minimax    import xbest
from minimax    import node

from power      import setwidth

from game_over  import drawmeter


#-----------------------------------------------------------------------------------------
def go_recalc():
    time.sleep(1)


#-----------------------------------------------------------------------------------------
def go_move():
    time.sleep(0.1)
    bestline=[]
    
    if( topcell()!=None ):
        drawcell(topcell())
        stabilize()

    curlev=setwidth(getmovecount())
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline,0)
    x=xbest()

    if( v==0 ):
        drawmeter(drawmeter()+1)
    else:
        drawmeter(0)


    #print( turn(), "["+str(int(v))+"]", pos2rc(x), node() )

    if( x!=None ):
        forw(x)

        #rating_store({v,curlev})
        #label_rate()


        for n in range(3):
            wtime=0.1

            drawcell(x)
            stabilize()
            time.sleep(wtime)

            drawtop()
            stabilize()
            time.sleep(wtime)




#-----------------------------------------------------------------------------------------
