print(__name__)


import sys
import builtins

import mod_sizes    as size

from mod_pvalue     import *
from mod_pos2rc     import *
from mod_cell       import cell


#-----------------------------------------------------------------------------------------
def data():
    d=dir(data)
    a=[]
    for v in d:
        if( v.startswith("__") ):
            continue
        a.append(v)
    a.sort()
    builtins.print("----------")
    for v in a:
        builtins.print(v,":",getattr(data,v))
    builtins.print("----------")

data.best=[]

data.CX=0   # index
data.VS=1   # sum
data.VT=2   # turn
data.VO=3   # oppo


#-----------------------------------------------------------------------------------------
def print():
    builtins.print( "turn=" + ("black" if (cell.movecount&1)==0 else "white") )
    builtins.print( "oppo=" + ("black" if (cell.movecount&1)!=0 else "white") )
    for x,v in enumerate(data.best):
        builtins.print(x, pos2rc(v[0]), v)


#-----------------------------------------------------------------------------------------
def movegen(total):
    #builtins.print("movegen",total)

    data.best.clear()

    if( cell.winner!=0 ):
        return None

    turn=1 if (cell.movecount&1)==0 else 0
    oppo=1 if (cell.movecount&1)!=0 else 0

    cnt=0
    minx=-1
    minv=-1
    maxturn=-1
    maxoppo=-1
    
    for i in range(size.MAXCELLS):
        cx=cell.spiral[i]
        c=cell.cells[cx]
        
        if( c.figure!=0 ):
            continue

        vt=c.fieldval[turn]
        vo=c.fieldval[oppo]
        vs=vt+vo
        
        if( vt>=PVALUE_EGY ):
            # azonnali nyeres lehetseges
            data.best=[(cx,vs,vt,vo)]
            return None
        
        if( maxoppo>=PVALUE_EGY ):
            # azonnali vesztes fenyeget
            continue    

        if( vs<=minv ):
            # erdektelen
            continue
       
        maxturn=max(maxturn,vt)    
        maxoppo=max(maxoppo,vo)    
        
        if( cnt<total ):
            data.best.append((cx,vs,vt,vo))
            cnt+=1
        else:
            minv=PVALUE_INFIN
            for x,v in enumerate(data.best):
                if( v[data.VS]<minv ):
                    minv=v[data.VS]
                    minx=x
            
            if( vs>minv ):
                data.best[minx]=(cx,vs,vt,vo)

    
    if( maxoppo>=PVALUE_EGY ):
        for x,v in enumerate(data.best):
            if( v[data.VS]>=PVALUE_EGY ):
                data.best=[v]
                return None
    

    if( maxoppo>=PVALUE_KET2 ):
        i=0
        while(i<cnt):
            #builtins.print(i,pos2rc(data.best[i][data.CX]),data.best[i],end=" ")

            if( data.best[i][data.VO]<PVALUE_KET2 and data.best[i][data.VT]<PVALUE_KET1 ):
                cnt-=1
                data.best.pop(i) # nem csak a vegerol lehet pop-olni
                # data.best[i]=data.best[cnt]
                # data.best.pop()
                # builtins.print("DEL")
            else:
                i+=1
                #builtins.print("KEEP")

    data.best.sort(reverse=True, key=lambda v:v[data.VS])

            
#-----------------------------------------------------------------------------------------
def posvalue(total=None):
    if( total!=None ):
        movegen(total)

    v=0
    if( cell.winner==1 ):
        v=-PVALUE_INFIN     # white won

    elif( cell.winner==2 ):
        v=PVALUE_INFIN      # black won

    else:
        for item in data.best:
            v+=item[data.VT]        
            v-=item[data.VO]        
        if( cell.movecount&1 ):
            v=-v
    return v


#-----------------------------------------------------------------------------------------
def candidates(total=None):
    if( total!=None ):
        movegen(total)
    list=[]
    for item in data.best:
        list.append(item[data.CX])
    return list


#-----------------------------------------------------------------------------------------
