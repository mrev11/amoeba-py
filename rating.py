

import cell 
from sizes  import *

class data():
    pass

data.rating=[None]*MAXCELLS
data.recalc=[None]*MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    mc=cell.getmovecount()
    print( "rating_store", mc)
    if( mc==0 ):
        pass
    elif( rp==None ):
        data.rating[mc]=None
    else:
        data.rating[mc]=rp

#-----------------------------------------------------------------------------------------
def rating_load(mc=None):
    rp=None    
    if( mc==None  ):
        mc=cell.getmovecount()
    if( mc==None ):
        rp=None    
    else:
        rp=data.rating[mc]
    return rp
    

#-----------------------------------------------------------------------------------------
def rating_reset():
    for x in range(MAXCELLS):
        data.rating[x]=None
    

#-----------------------------------------------------------------------------------------


