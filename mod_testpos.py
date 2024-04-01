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
    
    if(0):
        forw(rowcol2cx(3,2)); drawalt()
        forw(rowcol2cx(5,2)); drawalt()
        forw(rowcol2cx(3,3)); drawalt()
        forw(rowcol2cx(5,3)); drawalt()
        forw(rowcol2cx(3,4)); drawalt()
        forw(rowcol2cx(5,4)); drawalt()
        forw(rowcol2cx(3,5)); drawalt()

    elif(0):
        for x in range(10000):
            o1=ord(random.randbytes(1))
            o2=ord(random.randbytes(1))
            x=(o1*o2)%size.MAXCELLS
            if( figure(x)==0 ):
                forw(x)
            else:
                continue

    elif(0):
        x=0
        while( x<size.MAXCELLS ):
            forw(x)
            x+=1
            if( x%(size.TABLESIZE*4)==0 ):
                x+=1

    markmovecount()
    invalidate()
    stabilize()
    print("end testpos")


#-----------------------------------------------------------------------------------------
