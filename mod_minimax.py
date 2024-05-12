print(__name__)

import sys
import time

from    mod_gtk_proxy   import *

from    mod_sigint      import *
from    mod_pvalue      import *
from    mod_pos2rc      import *
from    mod_bestline    import *
from    mod_total_nodes import total_nodes

from    mod_cell        import cell
from    mod_cell        import turn_x
from    mod_cell        import turn_o
from    mod_cell        import turn
from    mod_cell        import forw
from    mod_cell        import back
from    mod_cell        import getmovecount
from    mod_cell        import winner

from    mod_draw_ctx    import *
from    mod_draw        import invalidate
from    mod_draw        import stabilize
from    mod_draw        import drawcell
from    mod_draw        import drawalt
from    mod_draw        import drawtop

from    mod_power       import setwidth
from    mod_power       import getwidth

import  mod_movegen     as movegen
import  mod_infolevel   as infolevel
import  mod_power       as power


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
    sys.stdout.flush()

data.nodes=None     # ennyi állást értékelt ki
data.xbest=None     # minimax futása után a legjobb lépés
data.width=None     # az elemzofa szelessege
data.turn=None      # ki gondolkodik
data.treshold=None
data.ilevel=None
data.wtime=0.3

#-----------------------------------------------------------------------------------------
def nodes():
    return data.nodes

#-----------------------------------------------------------------------------------------
def xbest():
    return data.xbest

#-----------------------------------------------------------------------------------------
def init_minimax(swflg=None):

    curlev=setwidth(getmovecount(),swflg)

    data.nodes=0
    data.xbest=None
    data.width=power.getwidth()

    if(getmovecount()%2==1):
        data.turn=1
    else:
        data.turn=2

    data.treshold=len(data.width)//2
    data.ilevel=infolevel.level
    
    return curlev



#-----------------------------------------------------------------------------------------
def minimax(depth,alfa,beta,bestline):
    #print("minimax>>",depth,alfa,beta,bestline)

    xopt=0
    vopt=0
    bestline1=[]
    
    data.nodes+=1
    depth+=1

    if( depth>len(data.width) ):
        vopt=movegen.posvalue(10)
        bestline.clear()
        return vopt

    candidates=movegen.candidates( data.width[depth-1],data.turn)

    if( len(candidates)==0 ):
        # elemzofa levele

        if( winner()==1 ):
            vopt=-PVALUE_INFIN
        elif( winner()==2):
            vopt= PVALUE_INFIN
        else:
            vopt=movegen.posvalue(10)
        return vopt

    if( enforced(candidates[0]) ):
        # kényszerhelyzet 
        if( depth<=1 ):
            # azonnal valaszol
            data.xbest=candidates[0]
            return None

    if( turn_x() ):
        vopt=-PVALUE_INFIN

        for x in candidates:
            forw(x)
            if( depth<=data.ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(data.wtime)
            vopt=max(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth<=data.ilevel ):
                #print("<<")
                drawcell(x)

            info(depth,x,vopt)

            if( vopt>alfa ):
                alfa=vopt
                xopt=x
                bestline.clear()
                bestline.extend(update_bestline(depth,x,vopt,bestline1))
                if( vopt>=beta ):
                    break

            if( vopt>PVALUE_INFIN-data.treshold ):
                break

        if( vopt==PVALUE_INFIN ):
            vopt-=(depth-1)


    if( turn_o() ):
        vopt=+PVALUE_INFIN

        for x in candidates:
            forw(x)
            if( depth<=data.ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(data.wtime)
            vopt=min(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth<=data.ilevel ):
                #print("<<")
                drawcell(x)

            info(depth,x,vopt)

            if( vopt<beta ):
                beta=vopt
                xopt=x
                bestline.clear()
                bestline.extend(update_bestline(depth,x,vopt,bestline1))
                if( vopt<=alfa ):
                    break

            if( vopt<-PVALUE_INFIN+data.treshold ):
                break

        if( vopt==-PVALUE_INFIN ):
            vopt+=(depth-1)

    if( depth==1 ):
        data.xbest=xopt

    return vopt


#-----------------------------------------------------------------------------------------
def info(depth,x,v):
    if( depth==1 ):
        print(turn(),f"[{v:5d}]",end=" ")
        print(cell.cells[x].cell_pattern(),end="")
        print("+" if force(x) else "")
    sys.stdout.flush()

#-----------------------------------------------------------------------------------------
def enforced(cx):
    enf=False
    if( turn_x() and cell.cells[cx].fieldval[0]>=PVALUE_EGY ):
        enf=True
    elif( turn_o() and cell.cells[cx].fieldval[1]>=PVALUE_EGY ):
        enf=True
    return enf

#-----------------------------------------------------------------------------------------
def force(cx):
    flag=False
    if( turn_o() and cell.cells[cx].fieldval[0]>=PVALUE_KET1 ): 
        if( power.data.power_white==None ):
            flag=power.data.movegen==0 # nem megy kulon
        else:
            flag=power.data.movegen_white==0 # kulon megy

    if( turn_x() and cell.cells[cx].fieldval[1]>=PVALUE_KET1 ): 
        if( power.data.power_black==None ):
            flag=power.data.movegen==0 # nem megy kulon
        else:
            flag=power.data.movegen_black==0 # kulon megy
    return flag


#-----------------------------------------------------------------------------------------
