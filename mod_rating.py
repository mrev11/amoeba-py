print(__name__)

import mod_sizes as size

from mod_pos2rc     import pos2rc
from mod_cell       import getmovecount


#-----------------------------------------------------------------------------------------
class data():
    pass

data.rating=[None]*size.MAXCELLS
data.recalc=[None]*size.MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    mc=getmovecount()

    # a ko lerakasa elott hivodik
    # tehat az elso ko lerakasa elott mc==0

    if( rp==None ):
        data.rating[mc]=None
    else:
        data.rating[mc]=rp

    # print("rating_store",mc,rp)
    # print(data.rating[0:10])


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
#-----------------------------------------------------------------------------------------
def recalc_store(rpm=None):

    mc=getmovecount()
    mc-=1
    
    # a ko lerakasa utan hivodik
    # tehat az elso ko lerakasa utan getmovecount()==1
    
    if( mc<0 or size.MAXCELLS<=mc ):
        pass
    elif( rpm==None ):
        data.recalc[mc]=None
    else:
        data.recalc[mc]=rpm

    # print("recalc_store",mc,rpm)
    # print(data.recalc[0:10])


#-----------------------------------------------------------------------------------------
def recalc_load(mc=None):
    rp=None    
    if( mc==None  ):
        mc=getmovecount()-1
    if( 0<=mc<size.MAXCELLS ):
        rp=data.recalc[mc]
    return rp
    

#-----------------------------------------------------------------------------------------
def recalc_string(mc=None):
    rpm=recalc_load(mc)
    if( rpm==None ):
        rpm=""
    else:
        r=str(int(rpm[0]))
        p=str(int(rpm[1]))
        m=pos2rc(rpm[2])
        rpm="("+r+"/"+p+":"+m+")"
    return rpm


#-----------------------------------------------------------------------------------------
def recalc_reset():
    for x in range(size.MAXCELLS):
        data.recalc[x]=None
    

#-----------------------------------------------------------------------------------------


