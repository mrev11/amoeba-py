print(__name__)


import math
import random
import ctypes as ct

import mod_sizes as size

from mod_ponttab    import *
from mod_pvalue     import *
from mod_pos2rc     import *


#-----------------------------------------------------------------------------------------
class cell():

    cells=[None]*size.MAXCELLS
    spiral=[None]*size.MAXCELLS
    movestack=[None]*size.MAXCELLS
    movecount=0
    moveforw=0
    winner=0  #1=white, 2=black
    save_move=[None]*size.MAXCELLS
    save_count=None
    save_forw=None

    ########## osztaly fuggvenyek

    def classinit():

        for row in range(0,size.TABLESIZE):
            for col in range(0,size.TABLESIZE):
                cell.cells[row*size.TABLESIZE+col]=cell(row,col)

        for n in range(0,size.MAXCELLS):
            cell.spiral[n]=n
            cell.cells[n].modval()

        randomize()





    def unset():
        # leszedi az utolso kovet
        if( cell.movecount>0 ):
            cell.movecount-=1
            c=cell.cells[ cell.movestack[cell.movecount] ]
            c.figure=0
            cell.winner=0
            c.modval()
            return c.count
        return None




    ########## objektum metodusok

    def __init__(self,row,col):
        self.row=row
        self.col=col
        self.dist=0
        self.figure=0
        self.count=row*size.TABLESIZE+col
        self.fieldval=[0,0]
        self.valuedir=[0,0]
        self.pattern=[(ct.c_int*8)(),(ct.c_int*8)(),(ct.c_int*8)(),(ct.c_int*8)(),]
        for d in range(4):
            for p in range(8):
                self.pattern[d][p]=3




    def set(self):
        # felteszi magat a tablara

        if( cell.winner==0 and cell.movecount<size.MAXCELLS ):
            cell.movestack[cell.movecount]=self.count
            cell.movecount+=1

            if( (cell.movecount&1)==0 ):
                self.figure=1 # 1=O=whit
                if( self.fieldval[0]>=PVALUE_EGY ):
                    cell.winner=self.figure

            else:
                self.figure=2 # 2=X=black
                if( self.fieldval[1]>=PVALUE_EGY ):
                    cell.winner=self.figure

            self.modval()
            return True
        return False



    def calcdist(self,r,c):
        # tavolsag r,c-tol
        d=math.sqrt( (self.row-r)**2 + (self.col-c)**2 )
        self.dist=d+ord(random.randbytes(1))/256.0 #+[0,1)


    def modval(self):

        ix=(-4,-3,-2,-1,1,2,3,4)

        ### kelet
        j=8
        for i in ix:
            j-=1
            x=self.count+i
            if( x<0 or size.MAXCELLS<=x ):
                continue
            c=cell.cells[x]
            if( not c.row==self.row ):
                continue
            c.pattern[0][j]=self.figure
            if( c.figure==0 ):
                c.calcval()

        ### észak-kelet
        j=8
        for i in ix:
            j-=1
            x=self.count-i*(size.TABLESIZE-1)
            if( x<0 or size.MAXCELLS<=x ):
                continue
            c=cell.cells[x]
            if( not c.row+c.col==self.row+self.col ):
                continue
            c.pattern[1][j]=self.figure
            if( c.figure==0 ):
                c.calcval()

        ### észak
        j=8
        for i in ix:
            j-=1
            x=self.count-i*(size.TABLESIZE)
            if( x<0 or size.MAXCELLS<=x ):
                continue
            c=cell.cells[x]
            if( not c.col==self.col ):
                continue
            c.pattern[2][j]=self.figure
            if( c.figure==0 ):
                c.calcval()

        ### dél-kelet
        j=8
        for i in ix:
            j-=1
            x=self.count+i*(size.TABLESIZE+1)
            if( x<0 or size.MAXCELLS<=x ):
                continue
            c=cell.cells[x]
            if( not c.row-c.col==self.row-self.col ):
                continue
            c.pattern[3][j]=self.figure
            if( c.figure==0 ):
                c.calcval()


    def calcval(self):

        self.fieldval[0]=0
        self.fieldval[1]=0
        self.valuedir[0]=-1
        self.valuedir[1]=-1

        p0=0
        p1=0
        for dir in range(4):
            p=ponttab(self.pattern[dir],1)

            self.fieldval[0]+=p
            if( p>p0 ):
                p0=p;
                self.valuedir[0]=dir;

            p=ponttab(self.pattern[dir],2);
            self.fieldval[1]+=p;
            if( p>p1 ):
                p1=p;
                self.valuedir[1]=dir;


#-----------------------------------------------------------------------------------------
def forw(cx=None):

    if( not cx==None ):
        if( cell.cells[cx].set() ):
            markmovecount()
            return True

    elif( cell.movecount<cell.moveforw ):
        c=cell.cells[ cell.movestack[cell.movecount] ]
        c.set()
        return True

    return False


#-----------------------------------------------------------------------------------------
def back():
    cx=cell.unset()
    return cx  # cellindex of unset stone or None


#-----------------------------------------------------------------------------------------
def getmovecount():
    return cell.movecount


#-----------------------------------------------------------------------------------------
def markmovecount():
    cell.moveforw=cell.movecount


#-----------------------------------------------------------------------------------------
def topcell():
    if( cell.movecount>0 ):
        tc=cell.movestack[cell.movecount-1]
        return tc
    return None


#-----------------------------------------------------------------------------------------
def figure(x):
    # 0=empty, 1=white, 2=black
    return cell.cells[x].figure


#-----------------------------------------------------------------------------------------
def winner():
    # 0=none, 1=white, 2=black
    return cell.winner


#-----------------------------------------------------------------------------------------
def turn_x():
    return (cell.movecount&1)==0


#-----------------------------------------------------------------------------------------
def turn_o():
    return (cell.movecount&1)!=0


#-----------------------------------------------------------------------------------------
def turn():
    return "O" if (cell.movecount&1) else "X"


#-----------------------------------------------------------------------------------------
# az alabbiak utolag lettek kiveve kozonseges fuggvenybe,
# hogy konnyebb legyen oket C implementacioval helyettesiteni
# (kozonseges fuggvenyt irni konnyu, objektumot irni komplikalt)
#-----------------------------------------------------------------------------------------
def cell_pattern(cx):
    self=cell.cells[cx]
    arrow=(chr(8594), chr(8599), chr(8593), chr(8600))
    str=f'{pos2rc(self.count):3}'
    for d in range(4):
        pat=""
        for p in range(0,8):
            code=self.pattern[d][p]
            if( code==0 ):
                pat+="-"
            elif( code==1 ):
                pat+="O"
            elif( code==2 ):
                pat+="X"
            else:
                pat+="?"
        str+=f' {arrow[d]}({pat[0:4]}.{pat[4:8]})'

    if( self.fieldval[0]>0 ):
        str+=f'{self.fieldval[0]:5}'
    else:
        str+=f'{"":5}'

    if( self.fieldval[1]>0 ):
        str+=f'{self.fieldval[1]:5}'
    else:
        str+=f'{"":5}'

    if( self.fieldval[0]>0 or self.fieldval[1]>0  ):
        str+=f'  [{self.fieldval[0]+self.fieldval[1]:3}]'
    else:
        str+=f'  [   ]'

    return str


#-----------------------------------------------------------------------------------------
def winner(x=None):
    if( x!=None ):
        cell.winner=x
    return cell.winner


#-----------------------------------------------------------------------------------------
def spiral():
    return cell.spiral


#-----------------------------------------------------------------------------------------
def save():
    for i in range(size.MAXCELLS):
        cell.save_move[i]=cell.movestack[i]
    cell.save_count=cell.movecount
    cell.save_forw=cell.moveforw


#-----------------------------------------------------------------------------------------
def restore():
    for i in range(size.MAXCELLS):
        cell.movestack[i]=cell.save_move[i]
    cell.movecount=cell.save_count
    cell.moveforw=cell.save_forw


#-----------------------------------------------------------------------------------------
def randomize(r=None,c=None):
    # kiszamitja a spiralt

    if( r==None ):
        r=size.TABLESIZE//2
        c=size.TABLESIZE//2
    elif( c==None ):
        cx=r
        r=cx//size.TABLESIZE
        c=cx%size.TABLESIZE

    for cx in range(size.MAXCELLS):
        cell.cells[cx].calcdist(r,c)

    cell.spiral.sort(key=lambda x:cell.cells[x].dist)


#-----------------------------------------------------------------------------------------
def fieldval(cx):
    return cell.cells[cx].fieldval


#-----------------------------------------------------------------------------------------
