
from sizes import *
from pvalue import *


#-----------------------------------------------------------------------------------------
class cell():

    cells=[None]*MAXCELLS
    spiral=[None]*MAXCELLS
    movestack=[None]*MAXCELLS
    movecount=0
    moveforw=None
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
            
            if( (cell.movecount&1) ):
                self.figure=ord('O')
                if( self.fieldval[0]>PVALUE_EGY ):
                    cell.winner=self.figure

            else:
                self.figure=ord('X')
                if( self.fieldval[1]>PVALUE_EGY ):
                    cell.winner=self.figure

            return True
        return False


#-----------------------------------------------------------------------------------------
def forw(x):
    return cell.cells[x].set()


#-----------------------------------------------------------------------------------------
def movecount():
    return cell.movecount


#-----------------------------------------------------------------------------------------
def topcell():
    if( cell.movecount>0 ):
        tc=cell.movestack[cell.movecount-1]
        #print("TOPCELL",tc)
        return tc
    return None


#-----------------------------------------------------------------------------------------
def figure(x):
    return cell.cells[x].figure


#-----------------------------------------------------------------------------------------







