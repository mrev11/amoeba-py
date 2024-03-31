print(__name__)

import os

from mod_pow    import *
from mod_cell   import turn_x
from mod_cell   import turn_o



#-----------------------------------------------------------------------------------------
def powerwidth():
    return data.width_current

#-----------------------------------------------------------------------------------------
def setpower(p):
    if( isinstance(p,int) ):
        data.power=None if(p==0) else width[p]
    else:
        data.power=None if(p=="auto") else powinit(p)

    #print("setpower",data.power)


#-----------------------------------------------------------------------------------------
def setwidth(movecount,recalc=False):
    #print("setwidth",movecount)

    if( (not recalc) and (movecount&1==0) and data.width_black!=None ):
        data.width_current=data.width_black

    elif( (not recalc)  and (movecount&1!=0) and data.width_white!=None ):
        data.width_current=data.width_white

    elif( data.power!=None ):
        data.width_current=data.power

    elif( movecount<=2 ):
        data.width_current=data.width[1]

    elif( movecount<=4 ):
        data.width_current=data.width[2]

    elif( movecount<=8 ):
        data.width_current=data.width[3]

    elif( movecount<=16 ):
        data.width_current=data.width[4]

    else:
        data.width_current=data.width[5]

    return current_level()


#-----------------------------------------------------------------------------------------
def current_level():
    level=[POW1,POW2,POW3,POW4,POW5,POW6,POW7,POW8]
    cw=str(data.width_current).replace(" ","")
    cl=0
    for x,v in enumerate(level):
        if( cw.find(v)>=0  ):
            cl=x+1
    return cl


#-----------------------------------------------------------------------------------------
def init_width():
    w=[None]*9
    w[1]=powinit(POW1)
    w[2]=powinit(POW2)
    w[3]=powinit(POW3)
    w[4]=powinit(POW4)
    w[5]=powinit(POW5)
    w[6]=powinit(POW6)
    w[7]=powinit(POW7)
    w[8]=powinit(POW8)
    return w

def powinit(p):
    p=p.split(",")
    for x,v in enumerate(p):
        p[x]=int(v)
    return p

#-----------------------------------------------------------------------------------------
def init_width_black():
    if( power_black()!=None ):
        p=int(power_black())
        p=max(1,p)
        p=min(8,p)
        print( "Black plays at power", p, data.width[p])
        return data.width[p]

#-----------------------------------------------------------------------------------------
def init_width_white():
    if( power_white()!=None ):
        p=int(power_white())
        p=max(1,p)
        p=min(8,p)
        print( "White plays at power", p, data.width[p] )
        return data.width[p]

#-----------------------------------------------------------------------------------------
def power_black():
    return power_black.power
power_black.power=os.environ.get("AMOEBA_POWER_BLACK")


#-----------------------------------------------------------------------------------------
def power_white():
    return power_white.power
power_white.power=os.environ.get("AMOEBA_POWER_WHITE")



#-----------------------------------------------------------------------------------------
def data():
    d=dir(data)
    a=[]
    for v in d:
        if( v.startswith("__") ):
            continue
        a.append(v)
    a.sort()
    print("----------")
    for v in a:
        print(v,":",getattr(data,v))
    print("----------")

data.width=None                 # [None, [4,4,3,3,2,2,1,1], ... ]
data.power=None                 # width egy eleme: None vagy [4,4,3,3,2,2,1,1], ...
data.width_black=None           # e.g. [4,4,3,3,2,2,1,1]
data.width_white=None           # e.g. [4,4,3,3,2,2,1,1]
data.width_current=None         # e.g. [4,4,3,3,2,2,1,1]

data.width=init_width()
data.width_black=init_width_black()
data.width_white=init_width_white()

#-----------------------------------------------------------------------------------------


