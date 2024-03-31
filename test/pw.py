#!/bin/python

import sys

from mod_pow   import *
from mod_power import *

#print(sys.argv)
movecount=(0 if(len(sys.argv)<=1) else int(sys.argv[1]))
print("mc",movecount)


#data()


setpower("auto")
#setpower(POW1)
#setpower(POW2)

setwidth(movecount)
data()
print( "black" if(movecount&1==0) else "white" )
print( "WIDTH", width() )
print( "CURLEV", current_level())


movecount+=1
setwidth(movecount)
data()
print( "black" if(movecount&1==0) else "white" )
print( "WIDTH", width() )
print( "CURLEV", current_level())












