
from sizes import *
from pvalue import *


#-----------------------------------------------------------------------------------------
class cell():

    cells=[None]*MAXCELLS
    spiral=[None]*MAXCELLS
    movestack=[None]*MAXCELLS
    movecount=0
    moveforw=0
    winner=' '
    save_move=[None]*MAXCELLS
    save_count=None
    save_forw=None

    # class initializer
    def init():
        for row in range(0,TABLESIZE):
            for col in range(0,TABLESIZE):
                cell.cells[row*TABLESIZE+col]=cell(row,col)

        #for i in range(MAXCELLS):
        #    cell.cells[i].out()



    # instance initializer
    def __init__(self,row,col):
        self.row=row
        self.col=col
        self.figure=" "
        self.count=row*TABLESIZE+col
        self.fieldval=[0,0]


    def out(self):
        print( "count={} row={} col={}".format(self.count, self.row, self.col) )


    def set(self):
        if( cell.winner==" " and cell.movecount<MAXCELLS ):

            cell.movestack[cell.movecount]=self.count
            cell.movecount+=1

            if( (cell.movecount&1)==0 ):
                self.figure='O'
                if( self.fieldval[0]>PVALUE_EGY ):
                    cell.winner=self.figure

            else:
                self.figure='X'
                if( self.fieldval[1]>PVALUE_EGY ):
                    cell.winner=self.figure

            return True
        return False

    def unset():
        # class method
        if( cell.movecount>0 ):
            cell.movecount-=1
            c=cell.cells[ cell.movestack[cell.movecount] ]
            c.figure=" "
            cell.winner=" "
            return c.count
        return None


#-----------------------------------------------------------------------------------------
def forw(x=None):

    if( not x==None ):
        if( cell.cells[x].set() ):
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
    print("BACK",cx, movecount())
    return cx  # cellindex of unset stone or None


#-----------------------------------------------------------------------------------------
def movecount():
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
    return cell.cells[x].figure


#-----------------------------------------------------------------------------------------







