

import time

from stabilize  import *
from pvalue     import *

from draw       import drawcell

from cell       import topcell
from cell       import movecount

from minimax    import minimax

from power      import setwidth


#-----------------------------------------------------------------------------------------
def go_recalc():
    time.sleep(1)


#-----------------------------------------------------------------------------------------
def go_move():
    time.sleep(0.1)
    bestline=[]
    
    if( topcell()!=None ):
        drawcell(topcell())
        #stabilize()

    curlev=setwidth(movecount())
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline,0)


#-----------------------------------------------------------------------------------------

