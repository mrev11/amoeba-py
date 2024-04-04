print(__name__)

import  traceback


import  mod_sizes       as size

from    mod_pos2rc      import pos2rc
from    mod_cell        import getmovecount


#-----------------------------------------------------------------------------------------
class data():
    pass

data.rating=[None]*size.MAXCELLS
data.recalc=[None]*size.MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    mc=getmovecount()
    data.rating[mc]=rp

    # a ko lerakasa elott hivodik
    # tehat az elso ko lerakasa elott mc==0
    # print("rating_store",mc,rp)
    # print(data.rating[0:10])


#-----------------------------------------------------------------------------------------
def rating_string(x=None):
    if( x==None ):
        x=getmovecount()-1
    rp=data.rating[x]
    if( rp==None ):
        rp="n.a."
    else:
        r=str(int(rp[0]))
        p=str(int(rp[1]))
        rp=r+"/"+p
    return rp


#-----------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------
def recalc_store(rpm=None):
    mc=getmovecount()
    data.recalc[mc]=rpm

    # a ko lerakasa elott hivodik
    # tehat az elso ko lerakasa elott mc==0
    # print("recalc_store",mc,rpm)
    # print(data.recalc[0:10])


#-----------------------------------------------------------------------------------------
def recalc_load():
    x=getmovecount()
    return data.recalc[x-1]


#-----------------------------------------------------------------------------------------
def recalc_string(x=None):
    if( x==None ):
        x=getmovecount()-1
    rpm=data.recalc[x]
    if( rpm==None ):
        rpm=""
    else:
        r=str(int(rpm[0]))
        p=str(int(rpm[1]))
        m=pos2rc(rpm[2])
        rpm="("+r+"/"+p+":"+m+")"   #(rating/power:move)
    return rpm


#-----------------------------------------------------------------------------------------


