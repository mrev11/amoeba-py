

import time

from pvalue     import *
from pos2rc     import *
from testpos    import *
from rating     import *

from draw       import stabilize
from draw       import drawcell
from draw       import drawtop

from cell       import getmovecount
from cell       import topcell
from cell       import turn
from cell       import forw

from minimax    import minimax
from minimax    import xbest
from minimax    import nodes

from power      import setwidth

from game_over  import drawmeter


#-----------------------------------------------------------------------------------------
def go_recalc():
    time.sleep(1)


#-----------------------------------------------------------------------------------------
def go_move():

    bestline=[]
    
    if( topcell()!=None ):
        drawcell(topcell())

    curlev=setwidth(getmovecount())
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline)
    x=xbest()
    
    if( v==0 ):
        drawmeter(drawmeter()+1)
    else:
        drawmeter(0)

    print( "Turn="+turn(), "Rating="+str(v), "Move="+pos2rc(x), "Nodes="+str(nodes()) )

    rating_store((v,curlev))
    label_rate()

    if( x!=None ):
        forw(x)

        for n in range(3):
            wtime=0.2

            drawcell(x)
            invalidate()
            stabilize()
            time.sleep(wtime)

            drawtop()
            invalidate()
            stabilize()
            time.sleep(wtime)




#-----------------------------------------------------------------------------------------
