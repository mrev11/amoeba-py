print(__name__)

import time
import random

import mod_sizes    as size

from mod_pos2rc     import *

from mod_cell       import cell
from mod_cell       import forw
from mod_cell       import markmovecount
from mod_cell       import figure

from mod_draw       import drawalt
from mod_draw       import drawtop
from mod_draw       import drawcell
from mod_draw       import invalidate
from mod_draw       import stabilize

#-----------------------------------------------------------------------------------------
def testpos():
    print("begin testpos")
    """
    forw(rowcol2cx(3,2)); drawalt()
    forw(rowcol2cx(5,2)); drawalt()
    forw(rowcol2cx(3,3)); drawalt()
    forw(rowcol2cx(5,3)); drawalt()
    forw(rowcol2cx(3,4)); drawalt()
    forw(rowcol2cx(5,4)); drawalt()
    forw(rowcol2cx(3,5)); drawalt()
    """

    """
    for x in range(10000):
        o1=ord(random.randbytes(1))
        o2=ord(random.randbytes(1))
        x=(o1*o2)%size.MAXCELLS
        if( figure(x)==0 ):
            forw(x)
        else:
            continue
    """

    x=0
    while( x<size.MAXCELLS ):
        forw(x)
        x+=1
        
        if( x%(size.TABLESIZE*4)==0 ):
            x+=1


    markmovecount()
    #cell.out()
    invalidate()
    stabilize()
    #time.sleep(5)
    print("end testpos")


#-----------------------------------------------------------------------------------------
