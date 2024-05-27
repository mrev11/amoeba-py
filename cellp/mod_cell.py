print(__name__)


import sys
import math
import random

from    mod_ponttab     import  *
from    mod_pvalue      import  *



#-----------------------------------------------------------------------------------------
def version():
    return "p"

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
    def __init__(self,x,d,m):
        self.cx=x               # szomszed cella indexe
        self.direction=d        # milyen iranyban van a szomszed
        self.mask=m             # modosulo bit pozicioja

class BEST():
    def __init__(self):
        self.cx=None            # cella index
        self.vo=0               # oppo  az ellenfel alakzatainak erteke
        self.vt=0               # turn  a sajat alakzatok erteke
        self.vs=0               # vo es vt osszege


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
    movegen_white=1000
    movegen_black=1000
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
        # cell.movegen_white=1000
        # cell.movegen_black=1000
        cell.save_move=[None]*cell.MAXCELLS
        cell.save_count=0
        cell.save_forw=0

        for row in range(0,cell.TABLESIZE):
            for col in range(0,cell.TABLESIZE):
                cell.cells[row*cell.TABLESIZE+col]=cell(row,col)

        for n in range(0,cell.MAXCELLS):
            cell.spiral[n]=n

        for n in range(0,cell.MAXCELLS):
            # nem lehet a cell konstruktorban
            cell.cells[n].initsiblings()

        randomize()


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
                self.siblings.append(SIBLING(x,KELET,mask))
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
                self.siblings.append(SIBLING(x,EKELET,mask))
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
                self.siblings.append(SIBLING(x,ESZAK,mask))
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
                self.siblings.append(SIBLING(x,DKELET,mask))
            else:
                self.wall[DKELET]|=mask
            mask=mask<<1
        self.wall[DKELET]=bitrev(self.wall[DKELET]);
  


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
    def unset(): # leszedi az utolso kovet (OSZTALY FUGGVENY)
        if( cell.movecount>0 ):
            cell.movecount-=1
            c=cell.cells[ cell.movestack[cell.movecount] ]
            c.figure=0
            cell.winner=0
            for s in c.siblings:
                if( cell.cells[s.cx].figure==0 ):
                    cell.cells[s.cx].poplayer()
            return c.count
        return None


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


    #######################################################
    def calcdist(self,r,c):  # újraszámolja a szomszéd cellák értékét
        # tavolsag r,c-tol
        d=math.sqrt( (self.row-r)**2 + (self.col-c)**2 )
        self.dist=d+ord(random.randbytes(1))/256.0 #+[0,1)


    #######################################################
    def updatesiblings(self):
        for sibling in self.siblings:
            c=cell.cells[sibling.cx]
            if( c.figure==0 ):
                lx=c.pushlayer()
                mask=sibling.mask
                dir=sibling.direction
                if( self.figure==1 ):
                    c.pattern[lx].white[dir]=c.pattern[lx].white[dir]|mask
                elif( self.figure==2 ):
                    c.pattern[lx].black[dir]=c.pattern[lx].black[dir]|mask
                c.calcval()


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
            fval.white+=ponttab( po[dir], px[dir]|pw[dir] )
            fval.black+=ponttab( px[dir], po[dir]|pw[dir] )



#-----------------------------------------------------------------------------------------
#-----------------------------------------------------------------------------------------
def cell_classinit():
    cell.classinit()

#-----------------------------------------------------------------------------------------
def save():
    for i in range(cell.MAXCELLS):
        cell.save_move[i]=cell.movestack[i]
    cell.save_count=cell.movecount
    cell.save_forw=cell.moveforw

#-----------------------------------------------------------------------------------------
def restore():
    for i in range(cell.MAXCELLS):
        cell.movestack[i]=cell.save_move[i]
    cell.movecount=cell.save_count
    cell.moveforw=cell.save_forw


#-----------------------------------------------------------------------------------------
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



#-----------------------------------------------------------------------------------------
def back():
    cx=cell.unset()
    return cx  # cellindex of unset stone or None


#-----------------------------------------------------------------------------------------
def candidates(total,turn):
    movegen(total,turn)
    list=[]
    for item in data.candidates:
        list.append(item[data.CX])
    return list

#-----------------------------------------------------------------------------------------
def fieldval(cx):
    layer=cell.cells[cx].layer
    fvo=cell.cells[cx].fieldval[layer].white
    fvx=cell.cells[cx].fieldval[layer].black
    return (fvo,fvx)

#-----------------------------------------------------------------------------------------
def figure(x):
    # 0=empty, 1=white, 2=black
    return cell.cells[x].figure


#-----------------------------------------------------------------------------------------
def force(cx):
    flag=False

    if( turn_o() and fieldval(cx)[0]>=PVALUE_KET1 ):
        flag=cell.movegen_white==0

    if( turn_x() and fieldval(cx)[1]>=PVALUE_KET1 ):
        flag=cell.movegen_black==0

    return flag


#-----------------------------------------------------------------------------------------
def forw(cx=None):

    if( not cx==None ):
        if( cell.cells[cx].set() ):
            return True

    elif( cell.movecount<cell.moveforw ):
        c=cell.cells[ cell.movestack[cell.movecount] ]
        c.set()
        return True

    return False


#-----------------------------------------------------------------------------------------
def getmovecount(): 
    return cell.movecount

#-----------------------------------------------------------------------------------------
def markmovecount():
    cell.moveforw=cell.movecount


#-----------------------------------------------------------------------------------------
def movegen_white(x):
    cell.movegen_white=x

#-----------------------------------------------------------------------------------------
def movegen_black(x):
    cell.movegen_black=x

#-----------------------------------------------------------------------------------------
def movestack(n):
    return cell.movestack[n]

#-----------------------------------------------------------------------------------------
def pos2rc(pos):
    if( pos==None ):
        r=""
        c=""
    else:
        r=chr(97+pos//cell.TABLESIZE)
        c=str(1+(pos%cell.TABLESIZE))
    return r+c


#-----------------------------------------------------------------------------------------
def posvalue(total):
    if( cell.winner==1 ):
        v=-PVALUE_INFIN     # white won

    elif( cell.winner==2 ):
        v=PVALUE_INFIN      # black won

    else:
        movegen(total)
        v=0
        for item in data.candidates:
            v+=item[data.VT]
            v-=item[data.VO]
        if( cell.movecount&1 ):
            v=-v
    return v


#-----------------------------------------------------------------------------------------
def print_movegen(turn=None):
    if not turn: turn=' '
    if turn==1: turn='O'
    if turn==2: turn='X'
    print(turn, len(data.candidates), end=" ")
    for item in data.candidates:
        print( f'({item[data.CX]},{item[data.VS]})', end=" "   )
    print()


#-----------------------------------------------------------------------------------------
def print_pattern(cx):
    self=cell.cells[cx]
    arrow=(chr(8594), chr(8599), chr(8593), chr(8600))
    str=f' {pos2rc(self.count):3}'
    for d in range(4):
        pat=""
        mask=0x100
        for m in range(8):
            mask=mask>>1
            if( self.wall[d]&mask ):
                pat+='?'
            elif( self.pattern[self.layer].white[d] & mask ):
                pat+='O'
            elif( self.pattern[self.layer].black[d] & mask ):
                pat+='X'
            else:
                pat+='-'

        str+=f' {arrow[d]}({pat[0:4]}.{pat[4:8]})'

    str+=' '

    vo=self.fieldval[self.layer].white
    vx=self.fieldval[self.layer].black
    vs=vo+vx

    if( vo>0 ):
        str+=f'{vo:5}'
    else:
        str+=f'{"":5}'

    if( vx>0 ):
        str+=f'{vx:5}'
    else:
        str+=f'{"":5}'

    if( vs>0 ):
        str+=f' [{vs:3}]'
    else:
        str+=f' [{"":3}]'


    force=" "
    if( turn_o() and cell.movegen_white==0 and vo>=PVALUE_KET1 ):
        force="+"
    if( turn_x() and cell.movegen_black==0 and vx>=PVALUE_KET1 ):
        force="+"
    str+=force


    print(str,end="")
    sys.stdout.flush()


#-----------------------------------------------------------------------------------------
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


#-----------------------------------------------------------------------------------------
def spiral(x,cx=None):
    if( cx!=None ):
        cell.spiral[x]=cx
    return cell.spiral[x]


#-----------------------------------------------------------------------------------------
def tablesize(size=None):
    if( size!=None  ):
        cell.TABLESIZE=size
        cell.MAXCELLS=size*size
    return cell.TABLESIZE


#-----------------------------------------------------------------------------------------
def topcell(): 
    if( cell.movecount>0 ):
        tc=cell.movestack[cell.movecount-1]
        return tc
    return None

#-----------------------------------------------------------------------------------------
def turn():
    return 'O' if (cell.movecount&1) else 'X'

#-----------------------------------------------------------------------------------------
def turn_o():
    return (cell.movecount&1)!=0

#-----------------------------------------------------------------------------------------
def turn_x():
    return (cell.movecount&1)==0


#-----------------------------------------------------------------------------------------
def winner():
    return cell.winner


#-----------------------------------------------------------------------------------------
# movegen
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

data.candidates=[]

data.CX=0   # index
data.VS=1   # sum
data.VT=2   # turn
data.VO=3   # oppo


#-----------------------------------------------------------------------------------------
def movegen(total,think=None):

    #sorrend!
    data.candidates.clear()

    if( cell.winner!=0 ):
        return None

    if( think==1 ):
        MOVEGEN=cell.movegen_white;
    elif( think==2 ):
        MOVEGEN=cell.movegen_black;
    else:
        MOVEGEN=1000;


    turn=1 if (cell.movecount&1)==0 else 0
    oppo=1 if (cell.movecount&1)!=0 else 0

    cnt=0
    minx=-1
    minv=-1
    maxturn=-1
    maxoppo=-1

    for i in range(cell.MAXCELLS):
        cx=cell.spiral[i]
        c=cell.cells[cx]

        if( c.figure!=0 ):
            continue

        if( cell.movecount&1==0 ):
            # fekete lep
            vo=c.fieldval[c.layer].white; # oppo
            vt=c.fieldval[c.layer].black; # turn
        else:     
            # feher lep
            vt=c.fieldval[c.layer].white; # oppo
            vo=c.fieldval[c.layer].black; # turn
        vs=vt+vo

        if( vt>=PVALUE_EGY ):
            # azonnali nyerolepes
            cnt=1
            data.candidates=[(cx,vs,vt,vo)]
            break






        if( maxoppo>=PVALUE_EGY ):
            # azonnali vesztes fenyeget
            # csak a nyerolepesek erdekesek
            continue




        maxturn=max(maxturn,vt)
        maxoppo=max(maxoppo,vo)

        if( maxoppo>=PVALUE_EGY ):
            # azonnali vesztes fenyeget
            # ha nem talalunk azonnali nyerest
            # akkor kotelezo lesz ide rakni

            cnt=1
            data.candidates=[(cx,vs,vt,vo)]
            continue








        if( vs<=minv and vt<PVALUE_KET1+MOVEGEN  ):
            # erdektelen
            continue


        if( vt>=PVALUE_KET1+MOVEGEN ):

            # kozbeiktathato lepes
            # eredmeny halmaz bovitve

            total+=1
            data.candidates.append((cx,vs,vt,vo))
            cnt+=1
            #print_movegen(think)




        elif( cnt<total ):
            data.candidates.append((cx,vs,vt,vo))
            cnt+=1
            #print_movegen(think)





        else:
            minv=PVALUE_INFIN
            for x,v in enumerate(data.candidates):
                if( v[data.VS]<minv ):
                    minv=v[data.VS]
                    minx=x





            if( vs>minv ):
                # ha jobb mint az eddigi minimum
                # akkor a minimalis helyere kerul
                data.candidates[minx]=(cx,vs,vt,vo)
                #print_movegen(think)









    if( cnt>1 ):
        data.candidates.sort(reverse=True, key=lambda v:v[data.VS] )
        pass
                     
    #print_movegen(think)

    return cnt

#-----------------------------------------------------------------------------------------









