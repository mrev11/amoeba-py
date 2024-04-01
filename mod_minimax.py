print(__name__)

import sys
import time

from mod_gtk_proxy  import *

from mod_sigint     import *
from mod_power      import *
from mod_pow        import *
from mod_pvalue     import *
from mod_pos2rc     import *
from mod_infolevel  import *

from mod_cell       import cell
from mod_cell       import turn_x
from mod_cell       import turn_o
from mod_cell       import forw
from mod_cell       import back
from mod_cell       import getmovecount

from mod_draw_ctx   import *
from mod_draw       import invalidate
from mod_draw       import stabilize
from mod_draw       import drawcell
from mod_draw       import drawalt
from mod_draw       import drawtop

import mod_movegen1 as movegen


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

data.nodes=None                     # ennyi állást értékelt ki
data.xbest=None                     # minimax futása után a legjobb lépés
data.treshold=0                     # ha megközelíti a nyerést, nem keres mégjobbat
data.movestack=[None]*size.MAXCELLS # csak debug
data.wtime=0.3

#-----------------------------------------------------------------------------------------
def nodes():
    return data.nodes

#-----------------------------------------------------------------------------------------
def xbest():
    return data.xbest

#-----------------------------------------------------------------------------------------
def minimax(depth,alfa,beta,bestline):
    #print("minimax>>",depth,alfa,beta,bestline)

    xopt=0
    vopt=0
    bestline1=[]
    width=powerwidth()
    ilevel=infolevel()

    if( depth==0 ):
        data.nodes=0
        data.xbest=None

    data.nodes+=1
    depth+=1

    if( depth>len(width) ):
        vopt=movegen.posvalue(10)
        bestline=[]
        return vopt

    candidates=movegen.candidates( width[depth-1] )
    
    if( depth==1 ):
        for cx in candidates:
            cell.cells[cx].outc()

    if( len(candidates)==0 ):
        vopt=-PVALUE_INFIN if turn_x() else PVALUE_INFIN
        return vopt


    if( turn_x() ):
        vopt=-PVALUE_INFIN

        for x in candidates:
            #data.movestack[depth]=x
            forw(x)
            if( depth<=ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(data.wtime)
            vopt=max(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth<=ilevel ):
                #print("<<")
                drawcell(x)
            #info(depth,x,vopt)

            if( vopt>alfa ):
                alfa=vopt
                xopt=x
                #bestline=update_bestline(depth,x,vopt,bestline1)
                if( vopt>=beta ):
                    break

            if( vopt>PVALUE_INFIN-data.treshold ):
                break

        if( vopt==PVALUE_INFIN ):
            vopt-=(depth-1)


    if( turn_o() ):
        vopt=+PVALUE_INFIN

        for x in candidates:
            #data.movestack[depth]=x
            forw(x)
            if( depth<=ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(data.wtime)
            vopt=min(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth<=ilevel ):
                #print("<<")
                drawcell(x)
            #info(depth,x,vopt)

            if( vopt<beta ):
                beta=vopt
                xopt=x
                #bestline=update_bestline(depth,x,vopt,bestline1)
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
