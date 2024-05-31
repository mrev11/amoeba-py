print(__name__)

import sys
import os

import mod_sizes    as size
import mod_power    as power
import mod_memo     as memo

from   mod_cell     import      tablesize


#--------------------------------------------------------------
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

data.amoebafile=None

data.tablesize=16
data.cellsize=48
data.tablecolor=(0.77,0.66,0.22)

data.power=0
data.powerblack=None
data.powerwhite=None

data.power_movegen=None
data.powerblack_movegen=None
data.powerwhite_movegen=None

data.contplay=0
data.blink=1

#--------------------------------------------------------------
# evironment variables
#--------------------------------------------------------------

if( None!=(v:=os.environ.get("AMOEBA_TABLESIZE")) ):
    v=int(v)
    v=max(10,v)
    v=min(24,v)
    data.tablesize=v

if( None!=(v:=os.environ.get("AMOEBA_CELLSIZE")) ):
    v=int(v)
    v=max(32,v)
    v=min(96,v)
    data.cellsize=v


if( None!=(v:=os.environ.get("AMOEBA_CONTINUOUS_PLAY")) ):
    v=int(v)
    v=max(-1,v)
    v=min(100,v)
    data.contplay=v

if( None!=(v:=os.environ.get("AMOEBA_BLINK")) ):
    v=int(v)
    v=max(0,v)
    v=min(10,v)
    data.blink=v


if( None!=(v:=os.environ.get("AMOEBA_POWER_BLACK")) ):
    if( 0<v.find("-")  ):
        data.powerblack_movegen='-'
        v=v.replace("-","")    
    if( 0<v.find("+")  ):
        data.powerblack_movegen='+'
        v=v.replace("+","")    
    v=int(v)
    v=max(0,v)
    v=min(8,v)
    data.powerblack=v


if( None!=(v:=os.environ.get("AMOEBA_POWER_WHITE")) ):
    if( 0<v.find("-")  ):
        data.powerwhite_movegen='-'
        v=v.replace("-","")    
    if( 0<v.find("+")  ):
        data.powerwhite_movegen='+'
        v=v.replace("+","")    
    v=int(v)
    v=max(0,v)
    v=min(8,v)
    data.powerwhite=v


if( None!=(v:=os.environ.get("AMOEBA_COLOR")) ):
    cc=v.split(",")
    if( len(cc)!=3 ):
        print( "Invalid color codes:",v )
    else:
        cc[0]=int(cc[0])
        cc[1]=int(cc[1])
        cc[2]=int(cc[2])
        cc[0]=max(cc[0],0)
        cc[0]=min(cc[0],100)
        cc[1]=max(cc[1],0)
        cc[1]=min(cc[1],100)
        cc[2]=max(cc[2],0)
        cc[2]=min(cc[2],100)
        data.tablecolor=(cc[0]/100.0,cc[1]/100.0,cc[2]/100.0)

#--------------------------------------------------------------
# command line argument
#--------------------------------------------------------------

opt=None
for x,v in enumerate(sys.argv):
    if( x==0 ):
        continue

    if( opt!=None ):
        if( opt=="-t" ):
            opt=None
            v=int(v)
            v=max(v,8)
            v=min(v,24)
            data.tablesize=v
            continue

        if( opt=="-p" ):
            opt=None
            if( 0<v.find("-") ):
                data.power_movegen='-'
                v=v.replace("-","")    
            if( 0<v.find("+") ):
                data.power_movegen='+'
                v=v.replace("+","")    
            v=int(v)
            v=max(v,0)
            v=min(v,8)
            data.power=v
            continue

    elif( v=="-t" ):
        opt=v

    elif( v=="-p" ):
        opt=v

    else:
        data.amoebafile=v
        v=memo.memoread(v)
        v=v[6:8]
        if( v.isdigit() ):
            v=int(v)
            v=max(v,8)
            v=min(v,24)
            data.tablesize=v
        
        

#--------------------------------------------------------------

if( data.amoebafile!=None ):
    basename=os.path.basename(data.amoebafile)
    if( basename.startswith("amoeba") ):
        tabsiz=basename[6:8]
        try:
            tabsiz=int(tabsiz)
        except:
            pass
        if( isinstance(tabsiz,int) and 10<=tabsiz<=24 ):
            data.tablesize=tabsiz
        

size.TABLESIZE  = data.tablesize
size.MAXCELLS   = data.tablesize*data.tablesize
size.CELLSIZE   = data.cellsize
size.RADIUS     = data.cellsize*0.3
size.ORIGO_X    = data.cellsize*5/6
size.ORIGO_Y    = data.cellsize*5/6

tablesize(data.tablesize)


power.setpower(data.power, data.powerblack, data.powerwhite)



