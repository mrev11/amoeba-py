

# egyszerűbb változat

import sys

from sizes  import *
from pvalue import *
from pos2rc import *

from cell   import cell

CX=0
VS=1 # sum
VT=2 # turn
VO=3 # oppo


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

data.best=[]


#-----------------------------------------------------------------------------------------
def prnbest():
    print( "turn=" + ("black" if (cell.movecount&1)==0 else "white") )
    print( "oppo=" + ("black" if (cell.movecount&1)!=0 else "white") )
    for x,v in enumerate(data.best):
        print(x, pos2rc(v[0]), v)


#-----------------------------------------------------------------------------------------
def movegen(total):
    #print("movegen",total)

    data.best.clear()

    if( cell.winner!=0 ):
        return data.best

    turn=1 if (cell.movecount&1)==0 else 0
    oppo=1 if (cell.movecount&1)!=0 else 0

    cnt=0
    minx=-1
    minv=-1
    maxturn=-1
    maxoppo=-1
    
    for i in range(ROWCOL):
        cx=cell.spiral[i]
        c=cell.cells[cx]
        
        if( c.figure!=0 ):
            continue

        vt=c.fieldval[turn]
        vo=c.fieldval[oppo]
        vs=vt+vo
        
        if( vt>=PVALUE_EGY ):
            # azonnali nyeres lehetsege
            data.best=(cx,vs,vt,vo)
            #prnbest()
            return data.best
        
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
                if( v[VS]<minv ):
                    minv=v[VS]
                    minx=x
            
            if( vs>minv ):
                data.best[minx]=(cx,vs,vt,vo)

    
    if( maxoppo>=PVALUE_EGY ):
        for x,v in enumerate(data.best):
            if( v[VS]>=PVALUE_EGY ):
                data.best=[v]
                #prnbest()
                return data.best
    

    if( maxoppo>=PVALUE_KET2 ):
        i=0
        while(i<cnt):
            #print(i,pos2rc(data.best[i][CX]),data.best[i],end=" ")

            if( data.best[i][VO]<PVALUE_KET2 and data.best[i][VT]<PVALUE_KET1 ):
                cnt-=1
                data.best[i]=data.best[cnt]
                data.best.pop()
                #print("DEL")
            else:
                i+=1
                #print("KEEP")

    data.best.sort(reverse=True, key=lambda v:v[VS])

    #prnbest()
    return data.best
            

#-----------------------------------------------------------------------------------------
def posvalue():
    return 0






#-----------------------------------------------------------------------------------------
