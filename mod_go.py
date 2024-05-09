print(__name__)


import time

import  mod_options     as opt

from    mod_pvalue      import *
from    mod_pos2rc      import *
from    mod_rating      import *

from    mod_draw        import invalidate
from    mod_draw        import stabilize
from    mod_draw        import drawcell
from    mod_draw        import drawtop

from    mod_cell        import cell
from    mod_cell        import getmovecount
from    mod_cell        import topcell
from    mod_cell        import turn
from    mod_cell        import forw
from    mod_cell        import back

from    mod_minimax     import minimax
from    mod_minimax     import xbest
from    mod_minimax     import nodes

from    mod_power       import setwidth
from    mod_power       import getwidth

from    mod_game_over   import drawmeter
from    mod_options     import data

from link import symtab

#-----------------------------------------------------------------------------------------
def go_move():

    bestline=[]

    if( topcell()!=None ):
        drawcell(topcell())

    curlev=setwidth(getmovecount())
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline)
    x=xbest()

    if( opt.data.contplay and v==0 ):
        drawmeter(drawmeter()+1)
    else:
        drawmeter(0)

    if( x!=None ):
        if( opt.data.contplay ):
            print("Game="+str(opt.data.contplay),end=" ")
        print( "Turn="+turn(), "Move="+str(getmovecount()+1)+":"+pos2rc(x), "Rating="+str(v), "Nodes="+str(nodes()), "Power="+str(getwidth()).replace(" ","")+movegenstr() )

        print('-----------------------------------------------------------------------------------------------------------')
        forw(x)
        rating_store( ratestr(v,curlev)     )
        recalc_store()
        bestline_store(bestline)
        symtab.gui.label_rate()

        for n in range(3):
            wtime=0.1

            drawcell(x)
            invalidate()
            stabilize()
            time.sleep(wtime)

            drawtop()
            invalidate()
            stabilize()
            time.sleep(wtime)


#-----------------------------------------------------------------------------------------
def go_recalc():

    bestline=[]

    cell.save()
    cx=back()
    if( cx==None ):
        return None
    drawcell(cx)

    curlev=setwidth(getmovecount(),True)
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline)
    x=xbest()

    if( x!=None ):
        print( "Turn="+turn(), "Move="+str(getmovecount()+1)+":"+pos2rc(x), "Rating="+str(v), "Nodes="+str(nodes()), "Power="+str(getwidth()).replace(" ","")+movegenstr() )
        print('===========================================================================================================')
        recalc_store((v,curlev,x))
        forw(x)

        for n in range(8):
            drawcell(x)
            invalidate()
            stabilize()
            time.sleep(0.2)

            drawtop()
            invalidate()
            stabilize()
            time.sleep(0.1)

        back()
        drawcell(x)

    forw(cx)
    drawtop()
    invalidate()
    cell.restore()


#-----------------------------------------------------------------------------------------
def movegenstr():
    mg=""
    if( opt.data.power_movegen ):
        mg=opt.data.power_movegen

    if( turn()=="X" and opt.data.powerblack ):
        if( opt.data.powerblack_movegen!=None  ):
            mg=opt.data.powerblack_movegen
        else:
            mg=""

    if( turn()=="O" and opt.data.powerwhite ):
        if( opt.data.powerwhite_movegen!=None  ):
            mg=opt.data.powerwhite_movegen
        else:
            mg=""

    return mg


#-----------------------------------------------------------------------------------------
def ratestr(v,curlev,movegen=""):
    rs=""
    if( v!=None ):
        rs=str(v)
        rs+="/"+str(curlev)
        rs+=movegen
    return rs 


#-----------------------------------------------------------------------------------------
