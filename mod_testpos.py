print(__name__)

import time

from mod_pos2rc     import *

from mod_cell       import cell
from mod_cell       import forw
from mod_cell       import markmovecount

from mod_draw       import drawalt
from mod_draw       import drawtop
from mod_draw       import drawcell
from mod_draw       import invalidate
from mod_draw       import stabilize

#-----------------------------------------------------------------------------------------
def testpos():
    print("begin testpos")
    forw(rowcol2cx(3,2)); drawalt()
    forw(rowcol2cx(5,2)); drawalt()
    forw(rowcol2cx(3,3)); drawalt()
    forw(rowcol2cx(5,3)); drawalt()
    forw(rowcol2cx(3,4)); drawalt()
    forw(rowcol2cx(5,4)); drawalt()
    forw(rowcol2cx(3,5)); drawalt()
    markmovecount()
    #cell.out()
    invalidate()
    stabilize()
    #time.sleep(5)
    print("end testpos")


#-----------------------------------------------------------------------------------------
