print(__name__)

import mod_sizes as size
from mod_cell  import getmovecount


#-----------------------------------------------------------------------------------------
class data():
    pass

data.rating=[None]*size.MAXCELLS
data.recalc=[None]*size.MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    mc=getmovecount()
    if( rp==None ):
        data.rating[mc]=None
    else:
        data.rating[mc]=rp

    #print("rating_store",mc,rp)
    #print(data.rating[0:10])


#-----------------------------------------------------------------------------------------
def rating_load(mc=None):
    rp=None    
    if( mc==None  ):
        mc=getmovecount()-1
    if( mc>=0 ):
        rp=data.rating[mc]
    return rp
    

#-----------------------------------------------------------------------------------------
def rating_string(mc=None):
    rp=rating_load(mc)
    if( rp==None ):
        rp="n.a."
    else:
        r=str(int(rp[0]))
        p=str(int(rp[1]))
        rp=r+"/"+p
    return rp


#-----------------------------------------------------------------------------------------
def rating_reset():
    for x in range(size.MAXCELLS):
        data.rating[x]=None
    

#-----------------------------------------------------------------------------------------


