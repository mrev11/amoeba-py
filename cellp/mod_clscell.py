print(__name__)


import sys
import math
import random

from    mod_ponttab     import  *
from    mod_pvalue      import  *


#-----------------------------------------------------------------------------------------
class PATTERN():
    def __init__(self):
        self.white=[0,0,0,0]    # feher alakzatok negy iranyban (1 alakzat==1 integer)
        self.black=[0,0,0,0]    # fekete alakzatok negy iranyban (1 alakzat==1 integer)


class FLDVAL():
    def __init__(self):
        self.white=0            # feher alakzatok osszpontszama
        self.black=0            # fekete alakzatok osszpontszama


class SIBLING():
    def __init__(self,c,d,m):
        self.cell=c             # szomszed cella referencia
        self.direction=d        # milyen iranyban van a szomszed
        self.mask=m             # modosulo bit pozicioja


#-----------------------------------------------------------------------------------------
class cell():

    TABLESIZE=12
    MAXCELLS=TABLESIZE*TABLESIZE
    MAXLAYER=33

    cells=None
    spiral=None
    movestack=None
    movecount=None
    moveforw=None
    winner=None
    best=None
    movegen_white=0
    movegen_black=0
    save_move=None
    save_count=None
    save_forw=None


    #######################################################
    def classinit():

        ponttab_init()

        cell.cells=[None]*cell.MAXCELLS
        cell.spiral=[None]*cell.MAXCELLS
        cell.movestack=[None]*cell.MAXCELLS
        cell.movecount=0
        cell.moveforw=0
        cell.winner=0  #1=white, 2=black
        cell.best=[]
        cell.save_move=[None]*cell.MAXCELLS
        cell.save_count=0
        cell.save_forw=0

        for row in range(0,cell.TABLESIZE):
            for col in range(0,cell.TABLESIZE):
                cell.cells[row*cell.TABLESIZE+col]=cell(row,col)

        for n in range(0,cell.MAXCELLS):
            # nem lehet a cell konstruktorban
            cell.cells[n].initsiblings()

        for n in range(0,cell.MAXCELLS):
            cell.spiral[n]=n

        cell.randomize()


    #######################################################
    def randomize(r=None,c=None):
        # kiszamitja a spiralt
    
        if( r==None ):
            r=cell.TABLESIZE//2
            c=cell.TABLESIZE//2
        elif( c==None ):
            cx=r
            r=cx//cell.TABLESIZE
            c=cx%cell.TABLESIZE
    
        for cx in range(cell.MAXCELLS):
            cell.cells[cx].calcdist(r,c)
    
        def dist(x):
            #print("KEY",x, cell.cells[x].dist)
            return cell.cells[x].dist
    
        cell.spiral.sort(key=dist)


    #######################################################
    def unset(): # leszedi az utolso kovet (OSZTALY FUGGVENY!)
        if( cell.movecount>0 ):
            cell.movecount-=1
            c=cell.cells[ cell.movestack[cell.movecount] ]
            c.figure=0
            cell.winner=0
            for sibling in c.siblings:
                if( sibling.cell.figure==0 ):
                    sibling.cell.poplayer()
            return c.count
        return None


    #######################################################
    def __init__(self,row,col):

        self.row=row
        self.col=col
        self.count=row*cell.TABLESIZE+col
        self.figure=0
        self.layer=0
        self.dist=0

        self.wall=[0,0,0,0]

        self.pattern=[]
        self.fieldval=[]
        for x in range(cell.MAXLAYER+1): 
            self.pattern.append(PATTERN())
            self.fieldval.append(FLDVAL())
        
        self.siblings=[]


    #######################################################
    def calcdist(self,r,c):  # tavolsag r,c-tol
        d=math.sqrt( (self.row-r)**2 + (self.col-c)**2 )
        self.dist=d+ord(random.randbytes(1))/256.0 #+[0,1)


    #######################################################
    def initsiblings(self):

        # nezi a szomszed cellakat,
        # tehat csak azutan hivhato,
        # miutan minden cella elkeszult
        # ezert nem lehet a cell konstruktoraban

        rowcol=cell.TABLESIZE*cell.TABLESIZE

        KELET   =0
        EKELET  =1
        ESZAK   =2
        DKELET  =3

        self.wall[KELET ]=0
        mask=1
        for i in range(-4,5):
            if( i==0 ):
                continue #onmaga
            x=self.count+i
            if( 0<=x<rowcol and cell.cells[x].row==self.row ):
                self.siblings.append(SIBLING(cell.cells[x],KELET,mask))
            else:
                self.wall[KELET]|=mask
            mask=mask<<1
        self.wall[KELET]=bitrev(self.wall[KELET]);

        self.wall[EKELET]=0
        mask=1
        for i in range(-4,5):
            if( i==0 ):
                continue #onmaga
            x=self.count-i*(cell.TABLESIZE-1)
            if( 0<=x<rowcol  and  cell.cells[x].row+cell.cells[x].col==self.row+self.col ):
                self.siblings.append(SIBLING(cell.cells[x],EKELET,mask))
            else:
                self.wall[EKELET]|=mask
            mask=mask<<1
        self.wall[EKELET]=bitrev(self.wall[EKELET]);

        self.wall[ESZAK ]=0
        mask=1
        for i in range(-4,5):
            if( i==0 ):
                continue #onmaga
            x=self.count-i*cell.TABLESIZE
            if( 0<=x<rowcol  and  cell.cells[x].col==self.col ):
                self.siblings.append(SIBLING(cell.cells[x],ESZAK,mask))
            else:
                self.wall[ESZAK]|=mask
            mask=mask<<1
        self.wall[ESZAK]=bitrev(self.wall[ESZAK]);

        self.wall[DKELET]=0
        mask=1
        for i in range(-4,5):
            if( i==0 ):
                continue #onmaga
            x=self.count+i*(cell.TABLESIZE+1)
            if( 0<=x<rowcol  and  cell.cells[x].row-cell.cells[x].col==self.row-self.col ):
                self.siblings.append(SIBLING(cell.cells[x],DKELET,mask))
            else:
                self.wall[DKELET]|=mask
            mask=mask<<1
        self.wall[DKELET]=bitrev(self.wall[DKELET]);
  

    #######################################################
    def updatesiblings(self):
        for sibling in self.siblings:
            if( sibling.cell.figure==0 ):
                lx=sibling.cell.pushlayer()
                mask=sibling.mask
                dir=sibling.direction
                if( self.figure==1 ):
                    sibling.cell.pattern[lx].white[dir]=sibling.cell.pattern[lx].white[dir]|mask
                elif( self.figure==2 ):
                    sibling.cell.pattern[lx].black[dir]=sibling.cell.pattern[lx].black[dir]|mask
                sibling.cell.calcval()


    #######################################################
    def pushlayer(self):
        assert self.layer<cell.MAXLAYER-1, "layer overflow"
        self.layer+=1;
        self.fieldval[self.layer].white=self.fieldval[self.layer-1].white;
        self.fieldval[self.layer].black=self.fieldval[self.layer-1].black;
        for d in range(4):
            self.pattern[self.layer].white[d]=self.pattern[self.layer-1].white[d];
            self.pattern[self.layer].black[d]=self.pattern[self.layer-1].black[d];
        return self.layer;


    #######################################################
    def poplayer(self):
        assert  self.layer>0, "layer underflow"
        self.layer-=1
        return self.layer


    #######################################################
    def calcval(self):  # kiszámítja a cella értékét

        fval=self.fieldval[self.layer]
        fval.white=0
        fval.black=0

        pat=self.pattern[self.layer]
        po=pat.white
        px=pat.black
        pw=self.wall;

        for dir in range(4):
            fval.white+=(v:=ponttab( po[dir], px[dir]|pw[dir]))
            if( v>=PVALUE_KET1 ):
                fval.white=fval.white|1
            fval.black+=(v:=ponttab( px[dir], po[dir]|pw[dir]))
            if( v>=PVALUE_KET1 ):
                fval.black=fval.black|1


    #######################################################
    def set(self): # felteszi magat a tablara (ONJEKTUM FUGGVENY)

        if( cell.winner==0 and cell.movecount<cell.MAXCELLS and self.figure==0 ):
            cell.movestack[cell.movecount]=self.count
            cell.movecount+=1

            if( (cell.movecount&1)==0 ):
                self.figure=1 # 1=O=white
                if( self.fieldval[self.layer].white>=PVALUE_EGY ):
                    cell.winner=self.figure

            else:
                self.figure=2 # 2=X=black
                if( self.fieldval[self.layer].black>=PVALUE_EGY ):
                    cell.winner=self.figure

            self.updatesiblings()
            return True
        return False


#-----------------------------------------------------------------------------------------
def bitrev(b):
    r=0
    b=b&0xff
    b=b|0x100
    while( b&0x1fe ):
        r=r<<1
        r|=(b&1)
        b=b>>1
    return r


#-----------------------------------------------------------------------------------------
