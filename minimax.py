
from gtk_proxy import gtk

import sys
import time
import sigint
import power
import draw_ctx
import movegen1 as movegen

from pow        import *
from pvalue     import *
from pos2rc     import *
from testpos    import *

from cell       import turn_x
from cell       import turn_o
from cell       import forw
from cell       import back
from cell       import getmovecount

from draw       import invalidate
from draw       import stabilize
from draw       import drawcell
from draw       import drawalt
from draw       import drawtop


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

data.nodes=None                 # ennyi állást értékelt ki
data.xbest=None                 # minimax futása után a legjobb lépés
data.treshold=0                 # ha megközelíti a nyerést, nem keres mégjobbat
data.movestack=[None]*ROWCOL    # csak debug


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
    width=power.width()

    if( depth==0 ):
        data.nodes=0
        data.xbest=None

    data.nodes+=1
    depth+=1

    if( depth>len(width) ):
        vopt=movegen.posvalue(10)
        bestline=[]
        return vopt

    #testpos()
    #print( "turn_x={} turn_o={}".format(turn_x(),turn_o()) )

    candidates=movegen.candidates( width[depth-1] )

    if( len(candidates)==0 ):
        vopt=-PVALUE_INFIN if turn_x() else PVALUE_INFIN
        return vopt


    if( turn_x() ):
        vopt=-PVALUE_INFIN

        for x in candidates:
            #data.movestack[depth]=x
            forw(x)
            if( depth==1 ):
                print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(0.3)
            vopt=max(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth==1 ):
                print("<<")
                drawcell(x)
                invalidate()
                stabilize()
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
            if( depth==1 ):
                print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
                invalidate()
                stabilize()
                time.sleep(0.3)
            vopt=min(vopt,minimax(depth,alfa,beta,bestline1))
            back()
            if( depth==1 ):
                print("<<")
                drawcell(x)
                invalidate()
                stabilize()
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
