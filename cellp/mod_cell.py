print(__name__)

import  sys

from    mod_clscell     import  cell
from    mod_pvalue      import  *
import  mod_movegen     as movegen


#-----------------------------------------------------------------------------------------
def version():
    return "p"


#-----------------------------------------------------------------------------------------
def movestack(n):
    return cell.movestack[n]


#-----------------------------------------------------------------------------------------
def getmovecount(): 
    return cell.movecount


#-----------------------------------------------------------------------------------------
def markmovecount():
    cell.moveforw=cell.movecount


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
    return cx


#-----------------------------------------------------------------------------------------
def candidates(total,turn):
    movegen.movegen(total,turn)
    list=[]
    for item in movegen.data.candidates:
        list.append(item[movegen.data.CX])
    return list


#-----------------------------------------------------------------------------------------
def posvalue(total):
    if( cell.winner==1 ):
        v=-PVALUE_INFIN     # white won

    elif( cell.winner==2 ):
        v=PVALUE_INFIN      # black won

    else:
        movegen.movegen(total)
        v=0
        for item in movegen.data.candidates:
            v+=item[movegen.data.VT]
            v-=item[movegen.data.VO]
        if( cell.movecount&1 ):
            v=-v
    return v


#-----------------------------------------------------------------------------------------
def fieldval(cx):
    c=cell.cells[cx]
    layer=c.layer
    fldval=c.fieldval[layer]
    return (fldval.white,fldval.black)


#-----------------------------------------------------------------------------------------
def figure(x):
    # 0=empty, 1=white, 2=black
    return cell.cells[x].figure


#-----------------------------------------------------------------------------------------
def winner():
    return cell.winner


#-----------------------------------------------------------------------------------------
def topcell(): 
    if( cell.movecount>0 ):
        tc=cell.movestack[cell.movecount-1]
        return tc
    return None


#-----------------------------------------------------------------------------------------
def cellidx(mc):
    if( 0<=mc<cell.movecount ):
        return cell.movestack[mc]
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
#-----------------------------------------------------------------------------------------
def cell_classinit():
    cell.classinit()


#-----------------------------------------------------------------------------------------
def tablesize(size=None):
    if( size!=None  ):
        cell.TABLESIZE=size
        cell.MAXCELLS=size*size
    return cell.TABLESIZE


#-----------------------------------------------------------------------------------------
def randomize(r=None,c=None):
    cell.randomize(r,c)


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
def movegen_white(x):
    cell.movegen_white=x


#-----------------------------------------------------------------------------------------
def movegen_black(x):
    cell.movegen_black=x


#-----------------------------------------------------------------------------------------
def pos2rc(pos): # belso
    if( pos==None ):
        r=""
        c=""
    else:
        r=chr(97+pos//cell.TABLESIZE)
        c=str(1+(pos%cell.TABLESIZE))
    return r+c


#-----------------------------------------------------------------------------------------
def print_movegen(turn=None): # belso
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
    if( turn_o() and cell.movegen_white&vo ):
        force="+"
    if( turn_x() and cell.movegen_black&vx ):
        force="+"
    str+=force


    print(str,end="")
    sys.stdout.flush()


#-----------------------------------------------------------------------------------------

