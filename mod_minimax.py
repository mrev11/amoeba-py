print(__name__)

import sys
import time

from    mod_gtk_proxy   import *

from    mod_sigint      import *
from    mod_pvalue      import *
from    mod_pos2rc      import *
from    mod_bestline    import *
from    mod_total_nodes import total_nodes

from    mod_cell        import fieldval
from    mod_cell        import print_pattern
from    mod_cell        import turn_x
from    mod_cell        import turn_o
from    mod_cell        import turn
from    mod_cell        import forw
from    mod_cell        import back
from    mod_cell        import getmovecount
from    mod_cell        import winner
from    mod_cell        import candidates
from    mod_cell        import posvalue

from    mod_draw_ctx    import *
from    mod_draw        import stabilize
from    mod_draw        import drawcell
from    mod_draw        import drawalt
from    mod_draw        import drawtop

from    mod_power       import setwidth
from    mod_power       import getwidth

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
data.ilevel=None
data.wtime=0.2

#-----------------------------------------------------------------------------------------
def nodes():
    return data.nodes

#-----------------------------------------------------------------------------------------
def xbest():
    return data.xbest

#-----------------------------------------------------------------------------------------
def init_minimax(swflg=None):

    curlev=setwidth(mc:=getmovecount(),swflg)

    data.nodes=0
    data.xbest=None
    data.width=power.getwidth()
    
    if(mc<5):
        data.width=[6,5,4,3,2,1]
    

    if(getmovecount()%2==1):
        data.turn=1
    else:
        data.turn=2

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
        vopt=posvalue(10)
        bestline.clear()
        return vopt

    candidate_moves=candidates( data.width[depth-1],data.turn)
    
    if( len(candidate_moves)==0 ):
        # elemzofa levele

        if( winner()==1 ):
            vopt=-PVALUE_INFIN
        elif( winner()==2):
            vopt= PVALUE_INFIN
        else:
            vopt=posvalue(10)
        return vopt

    if( enforced(candidate_moves[0]) ):
        # kényszerhelyzet
        if( depth<=1 ):
            # azonnal valaszol
            data.xbest=candidate_moves[0]
            return None

    if( turn_x() ):
        vopt=-PVALUE_INFIN

        for x in candidate_moves:
            forw(x)
            if( depth<=data.ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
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

            if( PVALUE_INFIN-vopt-depth<2 ):
                # 2 lepes tavolsagra vagyunk a fa leveletol 
                # 0 lepes tavolsag -> fekete nyerolepes, mar breakelt (alfa==beta)
                # 1 lepes tavolsag -> feher nyerolepes, masik program ag kezeli
                # 2 lepes tavolsag -> akkor jon ide
                # 3 vagy tobb      -> folytatja a ciklust
                #showpos(x,vopt,depth)
                break
                pass

        if( vopt==PVALUE_INFIN ):
            vopt-=(depth-1)


    if( turn_o() ):
        vopt=+PVALUE_INFIN

        for x in candidate_moves:
            forw(x)
            if( depth<=data.ilevel ):
                #print("alt>>",pos2rc(x), end=" "); sys.stdout.flush()
                drawalt()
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

            if( PVALUE_INFIN+vopt-depth<2 ): 
                #showpos(x,vopt,depth)
                break
                pass

        if( vopt==-PVALUE_INFIN ):
            vopt+=(depth-1)

    if( depth==1 ):
        data.xbest=xopt

    return vopt


#-----------------------------------------------------------------------------------------
def info(depth,x,v):
    if( depth==1 ):
        print(turn(),f"[{v:5d}]",end="")
        sys.stdout.flush()
        print_pattern(x)
        print()
        sys.stdout.flush()


#-----------------------------------------------------------------------------------------
def enforced(cx):
    enf=False
    if( turn_x() and fieldval(cx)[0]>=PVALUE_EGY ):
        enf=True
    elif( turn_o() and fieldval(cx)[1]>=PVALUE_EGY ):
        enf=True
    return enf


#-----------------------------------------------------------------------------------------
def enforce(cx):
    enf=False
    if( turn_o() and (fieldval(cx)[0]&1) ):
        enf=True
    elif( turn_x() and (fieldval(cx)[1]&1) ):
        enf=True
    return enf


#-----------------------------------------------------------------------------------------
def showpos(x,vopt,depth):

    # ha mar korabban elertuk az elemzofa levelet, akkor:

    # ilyen melyen vagyunk a faban (depth)  : depth                      
    # ilyen tavol vagyunk a leveltol (dist) : PVALUE_INFIN-vopt+1-depth  
    # INVARIANS                             : depth+dist+vopt=PVALUE+1

    dist=PVALUE_INFIN-abs(vopt)+1-depth

    forw(x)
    drawalt()
    stabilize()

    print( f'{getmovecount()}:{pos2rc(x)} vopt={vopt} depth={depth} dist={dist}', end='')
    input(" ...")

    back()
    drawcell(x)
    stabilize()


#-----------------------------------------------------------------------------------------
