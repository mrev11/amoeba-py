print(__name__)

import  os

import  mod_options as opt

from    mod_pow     import *
from    mod_cell    import movegen_white
from    mod_cell    import movegen_black
from    mod_cell    import turn_o
from    mod_cell    import turn_x


#-----------------------------------------------------------------------------------------
def data():
    d=dir(data)
    a=[]
    for v in d:
        if( v.startswith("_") ):
            continue
        a.append(v)
    a.sort()
    print("----------")
    for v in a:
        print(v,":",getattr(data,v))
    print("----------")

data.power=None                 # 0,1,2,...,8 (index)
data.power_black=None           # 0,1,2,...,8 (index)
data.power_white=None           # 0,1,2,...,8 (index)

data.width=None                 # [None, [4,4,3,3,2,2,1,1], ... ]
data.width_black=None           # e.g. [4,4,3,3,2,2,1,1]
data.width_white=None           # e.g. [4,4,3,3,2,2,1,1]
data.width_current=None         # e.g. [4,4,3,3,2,2,1,1]

data.movegen_black=1000
data.movegen_white=1000


#-----------------------------------------------------------------------------------------
def setpower(p,pbl=None,pwh=None):

    if( isinstance(p,int) ):
        data.power=p
        data.power=max(0,data.power)
        data.power=min(8,data.power)

    elif( p=="auto" ):
        data.power=0

    else:
        data.power=0
        level=[POW1,POW2,POW3,POW4,POW5,POW6,POW7,POW8]
        for x,v in enumerate(level):
            if( p.find(v)>=0  ):
                data.power=x+1

    data.width=init_width()

    if( pbl!=None ):
        data.power_black=pbl
        data.width_black=init_width_black()

    if( pwh!=None ): 
        data.power_white=pwh
        data.width_white=init_width_white()

    #data()


#-----------------------------------------------------------------------------------------
def getpower():
    return data.power


#-----------------------------------------------------------------------------------------
def setwidth(movecount,recalc=False):

    if( (not recalc) and (movecount&1==0) and data.width_black!=None ):
        data.width_current=data.width_black

    elif( (not recalc) and (movecount&1!=0) and data.width_white!=None ):
        data.width_current=data.width_white

    elif( data.power!=0 ):
        data.width_current=data.width[data.power]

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

    if( turn_x() and data.movegen_black==0 ):
        data.width_current=data.width_current.copy()
        data.width_current.append(0)
        data.width_current.append(0)

    if( turn_o() and data.movegen_white==0 ):
        data.width_current=data.width_current.copy()
        data.width_current.append(0)
        data.width_current.append(0)


    #print("setwidth",data.width_current)

    return current_level()


#-----------------------------------------------------------------------------------------
def getwidth():
    return data.width_current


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

    if( opt.data.power_movegen=='+' ):
        data.movegen_white=0
        data.movegen_black=0
    if( opt.data.power_movegen=='-' ):
        data.movegen_white=1000
        data.movegen_black=1000

    movegen_white(data.movegen_white) # mod_cell
    movegen_black(data.movegen_black) # mod_cell

    return w

def powinit(p):
    p=p.split(",")
    for x,v in enumerate(p):
        p[x]=int(v)
    return p


#-----------------------------------------------------------------------------------------
def init_width_black():
    if( data.power_black!=None ):
        p=data.power_black
        p=max(1,p)
        p=min(8,p)

        if( opt.data.powerblack_movegen=='+' ):
            data.movegen_black=0
        if( opt.data.powerblack_movegen=='-' ):
            data.movegen_black=1000
        movegen_black(data.movegen_black) # mod_cell

        pw=str(p)
        if( opt.data.powerblack_movegen ):
            pw+=opt.data.powerblack_movegen

        print( "Black plays at power", pw, data.width[p])
        return data.width[p]


#-----------------------------------------------------------------------------------------
def init_width_white():
    if( data.power_white!=None ):
        p=data.power_white
        p=max(1,p)
        p=min(8,p)

        if( opt.data.powerwhite_movegen=='+' ):
            data.movegen_white=0
        if( opt.data.powerwhite_movegen=='-' ):
            data.movegen_white=1000
        movegen_white(data.movegen_white) # mod_cell

        pw=str(p)
        if( opt.data.powerwhite_movegen ):
            pw+=opt.data.powerwhite_movegen

        print( "White plays at power", pw, data.width[p] )
        return data.width[p]


#-----------------------------------------------------------------------------------------


