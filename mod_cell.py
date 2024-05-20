print(__name__)


import sys
import math
import random
import ctypes as ct

from    mod_ponttab     import *
from    mod_pvalue      import *

import  link

#-----------------------------------------------------------------------------------------
class cell():

    TABLESIZE=12
    MAXCELLS=TABLESIZE*TABLESIZE
    cells=None
    spiral=None
    movestack=None
    movecount=None
    moveforw=None
    winner=None
    save_move=None
    save_count=None
    save_forw=None

    ########## osztaly fuggvenyek

    def classinit():

        cell.cells=[None]*cell.MAXCELLS
        cell.spiral=[None]*cell.MAXCELLS
        cell.movestack=[None]*cell.MAXCELLS
        cell.movecount=0
        cell.moveforw=0
        cell.winner=0  #1=white, 2=black
        cell.save_move=[None]*cell.MAXCELLS
        cell.save_count=None
        cell.save_forw=None

        for row in range(0,cell.TABLESIZE):
            for col in range(0,cell.TABLESIZE):
                cell.cells[row*cell.TABLESIZE+col]=cell(row,col)

        for n in range(0,cell.MAXCELLS):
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
        self.count=row*cell.TABLESIZE+col
        self.fieldval=[0,0]
        self.valuedir=[0,0]
        self.pattern=[(ct.c_int*8)(),(ct.c_int*8)(),(ct.c_int*8)(),(ct.c_int*8)(),]
        for d in range(4):
            for p in range(8):
                self.pattern[d][p]=3



    def set(self):
        # felteszi magat a tablara

        if( cell.winner==0 and cell.movecount<cell.MAXCELLS ):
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
            if( x<0 or cell.MAXCELLS<=x ):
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
            x=self.count-i*(cell.TABLESIZE-1)
            if( x<0 or cell.MAXCELLS<=x ):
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
            x=self.count-i*(cell.TABLESIZE)
            if( x<0 or cell.MAXCELLS<=x ):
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
            x=self.count+i*(cell.TABLESIZE+1)
            if( x<0 or cell.MAXCELLS<=x ):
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
def cell_classinit():
    cell.classinit()

#-----------------------------------------------------------------------------------------
def movestack(n):
    return cell.movestack[n]

#-----------------------------------------------------------------------------------------
def print_pattern(cx):
    self=cell.cells[cx]
    arrow=(chr(8594), chr(8599), chr(8593), chr(8600))
    str=f' {pos2rc(self.count):3}'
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

    print(str,end="")
    sys.stdout.flush()


#-----------------------------------------------------------------------------------------
def winner(x=None):
    if( x!=None ):
        cell.winner=x
    return cell.winner


#-----------------------------------------------------------------------------------------
def spiral(x,cx=None):
    if( cx!=None ):
        cell.spiral[x]=cx
    return cell.spiral[x]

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
def fieldval(cx):
    return cell.cells[cx].fieldval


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

    #print("MOVEGEN>",total,think)

    power=link.symtab.power
    MOVEGEN=power.data.movegen;
    if( think==1 and power.data.power_white ):
        MOVEGEN=power.data.movegen_white;
    if( think==2 and power.data.power_black ):
        MOVEGEN=power.data.movegen_black;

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

        vt=c.fieldval[turn]
        vo=c.fieldval[oppo]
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
def candidates(total,turn):
    movegen(total,turn)
    list=[]
    for item in data.candidates:
        list.append(item[data.CX])
    return list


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
def force(cx):
    flag=False
    if( turn_o() and fieldval(cx)[0]>=PVALUE_KET1 ):
        if( power.data.power_white==None ):
            flag=power.data.movegen==0 # nem megy kulon
        else:
            flag=power.data.movegen_white==0 # kulon megy

    if( turn_x() and fieldval(cx)[1]>=PVALUE_KET1 ):
        if( power.data.power_black==None ):
            flag=power.data.movegen==0 # nem megy kulon
        else:
            flag=power.data.movegen_black==0 # kulon megy
    return flag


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
def tablesize(size=None):
    if( size!=None  ):
        cell.TABLESIZE=size
        cell.MAXCELLS=size*size
    return cell.TABLESIZE


#-----------------------------------------------------------------------------------------
def movegen_white(x):
    pass


#-----------------------------------------------------------------------------------------
def movegen_black(x):
    pass


#-----------------------------------------------------------------------------------------
