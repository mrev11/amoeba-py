print(__name__)

import mod_sizes as size


#-----------------------------------------------------------------------------------------
def pos2rc(pos):
    if( pos==None ):
        r="-"
        c="-"
    else:
        r=chr(97+pos//size.TABLESIZE)
        c=str(1+(pos%size.TABLESIZE))
    return r+c


#-----------------------------------------------------------------------------------------
def rc2pos(rc):
    row=ord(rc[0:1])-97
    col=int(rc[1:])-1
    return  row*size.TABLESIZE+col


#-----------------------------------------------------------------------------------------
def cx2rowcol(cx):
    r=cx//size.TABLESIZE
    c=cx%size.TABLESIZE
    return r,c


#-----------------------------------------------------------------------------------------
def rowcol2cx(r,c):
    return r*size.TABLESIZE+c


#-----------------------------------------------------------------------------------------
    