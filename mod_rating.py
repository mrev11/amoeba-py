print(__name__)

import  sys
import  traceback


import  mod_sizes       as size

from    mod_pos2rc      import pos2rc
from    mod_cell        import getmovecount


#-----------------------------------------------------------------------------------------
class data():
    pass

data.rating=[None]*size.MAXCELLS
data.recalc=[None]*size.MAXCELLS
data.bestline=[None]*size.MAXCELLS


#-----------------------------------------------------------------------------------------
def rating_store(rp=None):
    assert isinstance(rp,(type(None),str) )

    mc=getmovecount()
    if( mc>0 ):
        data.rating[mc-1]=rp


def rating_string(mc=None):
    if( mc==None ):
        mc=getmovecount()

    rp=None
    if( 1<=mc<=getmovecount() ):
        rp=data.rating[mc-1]
    if( rp==None ):
        rp=""
    return rp


def rating_value(mc=None):
    value=None
    if( mc==None ):
        mc=getmovecount()
    if( 1<=mc<=getmovecount() ):
        v=data.rating[mc-1]
        if( v!=None ):
            v=v.split("/")
            if( len(v)>=1 ):
                v=int(v[0])
                value=v
    #print("RATING_VALUE",mc,value);sys.stdout.flush()
    return value


#-----------------------------------------------------------------------------------------
def recalc_store(rpm=None):
    assert isinstance(rpm,(type(None),str) )

    mc=getmovecount()
    if( mc>0 ):
        data.recalc[mc-1]=rpm


def recalc_string(mc=None):
    if( mc==None ):
        mc=getmovecount()

    rpm=None
    if( 0<=mc<=getmovecount() ):
        rpm=data.recalc[mc-1]
    if( rpm==None ):
        rpm=""
    return rpm


def recalc_value(mc=None):
    value=None
    if( mc==None ):
        mc=getmovecount()
    if( 1<=mc<=getmovecount() ):
        v=data.recalc[mc-1]
        if( v!=None ):
            v=v.split("/")
            if( len(v)>=1 ):
                v=int(v[0])
                value=v
    #print("RECALC_VALUE",mc,value);sys.stdout.flush()
    return value


#-----------------------------------------------------------------------------------------
def bestline_store(line=None):
    mc=getmovecount()
    if( mc>0 ):
        data.bestline[mc-1]=line.copy() # aclone


def bestline_array( mc=None ):
    if( mc==None ):
        mc=getmovecount()

    line=None
    if( 1<=mc<=getmovecount() ):
        line=data.bestline[mc-1]
    if( line==None ):
        line=[]
    return line

def bestline_string( mc=None ):
    if( mc==None ):
        mc=getmovecount()

    x=None
    if( 1<=mc<=getmovecount() ):
        line=data.bestline[mc-1]
        if( line ):
            x=pos2rc(line[0])
            for i in range(1,len(line)):
                x+=","+pos2rc(line[i])

    if( x==None  ):
        x=""        
    return x

#-----------------------------------------------------------------------------------------

    