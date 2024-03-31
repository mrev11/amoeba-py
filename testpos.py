print(__name__)

import time
from pos2rc import *

from cell import cell
from cell import forw
from cell import markmovecount

from draw import drawalt
from draw import drawtop
from draw import drawcell
from draw import invalidate
from draw import stabilize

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
