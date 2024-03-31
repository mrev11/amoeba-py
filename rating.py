print(__name__)



import cell

from sizes  import *


#-----------------------------------------------------------------------------------------
class data():
    pass

data.rating=[None]*MAXCELLS
data.recalc=[None]*MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    mc=getmovecount()
    print( "rating_store", mc, rp)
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
def rating_string(mc=None):
    rp=rating_load(mc)
    if( rp==None ):
        rp=""
    else:
        r=str(int(rp[0]))
        p=str(int(rp[1]))
        rp=r+"/"+p
    return rp


#-----------------------------------------------------------------------------------------
def rating_reset():
    for x in range(MAXCELLS):
        data.rating[x]=None
    

#-----------------------------------------------------------------------------------------


