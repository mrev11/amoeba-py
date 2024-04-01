print(__name__)

def infolevel(x=None):
    if( x!=None ):
        infolevel.level=x
    return infolevel.level

infolevel.level=1

