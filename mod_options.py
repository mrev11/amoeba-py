print(__name__)

import sys
import os

import mod_sizes as size
from  mod_power import *

#--------------------------------------------------------------

tablesize=12
power=0
amoebafile=None

cellsize=48
contplay=0
powerblack=None
powerwhite=None
tablecolor=(0.77,0.66,0.22)

#--------------------------------------------------------------

opt=None
for v in sys.argv:

    if( opt!=None ):
        if( opt=="-t" ):
            opt=None
            v=int(v)
            v=max(v,8)
            v=min(v,24)
            tablesize=v
            continue

        if( opt=="-p" ):
            opt=None
            v=int(v)
            v=max(v,0)
            v=min(v,8)
            power=v
            continue

        amoebafile=v

    elif( v=="-t" ):
        opt=v

    elif( v=="-p" ):
        opt=v



if( None!=(v:=os.environ.get("AMOEBA_CELLSIZE")) ):
    v=int(v)
    v=max(32,v)
    v=min(64,v)
    cellsize=v


if( None!=(v:=os.environ.get("AMOEBA_CONTINUOUS_PLAY")) ):
    v=int(v)
    v=max(0,v)
    v=min(100,v)
    contplay=v


if( None!=(v:=os.environ.get("AMOEBA_POWER_BLACK")) ):
    v=int(v)
    v=max(0,v)
    v=min(8,v)
    powerblack=v


if( None!=(v:=os.environ.get("AMOEBA_POWER_WHITE")) ):
    v=int(v)
    v=max(0,v)
    v=min(8,v)
    powerwhite=v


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
        tablecolor=(cc[0]/100.0,cc[1]/100.0,cc[2]/100.0)
        print(tablecolor)

size.CELLSIZE=cellsize
size.RADIUS=cellsize*0.3
size.TABLESIZE=tablesize
size.MAXCELLS=tablesize*tablesize

