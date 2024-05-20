print(__name__)


import time
import sys

import  mod_options     as opt

from    mod_pvalue      import *
from    mod_pos2rc      import *
from    mod_rating      import *

from    mod_draw        import invalidate
from    mod_draw        import stabilize
from    mod_draw        import drawcell
from    mod_draw        import drawtop

from    mod_cell        import save
from    mod_cell        import restore
from    mod_cell        import getmovecount
from    mod_cell        import topcell
from    mod_cell        import turn
from    mod_cell        import forw
from    mod_cell        import back

from    mod_minimax     import init_minimax
from    mod_minimax     import minimax
from    mod_minimax     import xbest
from    mod_minimax     import nodes

from    mod_power       import setwidth
from    mod_power       import getwidth

from    mod_game_over   import drawmeter
from    mod_total_nodes import total_nodes

from link import symtab

#-----------------------------------------------------------------------------------------
def go_move():

    bestline=[]


    if( topcell()!=None ):
        drawcell(topcell())


    print('-----------------------------------------------------------------------------------')
    if( opt.data.contplay>1 ):
        print("Game="+str(1+symtab.game_over.game_over.gamecount)+"/"+str(opt.data.contplay),end=" ")
        print("Move="+str(getmovecount()),end=" " )
        print("Draw="+str(drawmeter()))
    sys.stdout.flush()

    curlev=init_minimax()
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline)
    x=xbest()

    if( opt.data.contplay and v!=None and v==0 ):
        drawmeter(drawmeter()+1)
    else:
        drawmeter(0)


    total_nodes(symtab.minimax.data.nodes)

    if( x!=None ):

        rts=ratestr(v,curlev) # forw elott
        pws=powstr(curlev)    # forw elott

        print()
        print(turn(),end=" ")
        if( v!=None ):
            print(f'[{v:5}]',end=" ")
        else:
            print(f'[{"":5}]',end=" ")
        print(f'{pos2rc(x):3}',end="  ")
        print(f'Nodes={nodes():,}',end="  ")
        print(f'Power={powstr(curlev)}',end="  ")
        print(line2str(bestline,v))
        sys.stdout.flush()


        forw(x)

        rating_store(rts)
        recalc_store()
        bestline_store(bestline)
        symtab.gui.label_rate()

        wtime=0.1
        for n in range(opt.data.blink):

            drawtop()
            invalidate()
            stabilize()
            time.sleep(wtime)

            drawcell(x)
            invalidate()
            stabilize()
            time.sleep(wtime)

        drawtop()
        invalidate()
        stabilize()
        time.sleep(0.02)


#-----------------------------------------------------------------------------------------
def go_recalc():

    bestline=[]

    save()
    cx=back()
    if( cx==None ):
        return None
    drawcell(cx)

    print('===================================================================================')
    sys.stdout.flush()

    curlev=init_minimax(True)
    v=minimax(0,-PVALUE_INFIN,PVALUE_INFIN,bestline)
    x=xbest()

    if( x!=None ):

        rts=calcstr(v,curlev,x) # forw elott
        pws=powstr(curlev)      # forw elott

        print()
        print( turn(), end=" ")
        if( v!=None ):
            print(f'[{v:5}]',end=" ")
        else:
            print(f'[{"":5}]',end=" ")
        print(f'{pos2rc(x):3}',end="  ")
        print(f'Nodes={nodes():,}',end="  ")
        print(f'Power={powstr(curlev)}',end="  ")
        print(line2str(bestline,v))
        sys.stdout.flush()


        forw(x)

        recalc_store(rts )
        bestline_store(bestline)
        symtab.gui.label_rate()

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
    restore()

#-----------------------------------------------------------------------------------------
def line2str(line,v):
    x=""
    if( len(line)>0 and v!=None ):
        x=str(len(line))+":"
        x+=pos2rc(line[0])
        for n in range(1,len(line)):
            x+=","+pos2rc(line[n])
        next
        if( abs(v)>9000 ):
            x+="#"
    return x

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
def powstr(x): # forw() elott kell hivni
    return str(x).strip()+movegenstr()


#-----------------------------------------------------------------------------------------
def ratestr(v,curlev):
    rs=""
    if( v!=None ):
        rs=str(v)+"/"+powstr(curlev)
    return rs


#-----------------------------------------------------------------------------------------
def calcstr(v,curlev,move):
    cs=""
    if( v!=None ):
        cs=ratestr(v,curlev)
        cs+=":"+pos2rc(move)
    return cs

#-----------------------------------------------------------------------------------------
