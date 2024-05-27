#!/bin/python

import  sys
import  inspect

#import  link
#link.load.debug=True
#link.load( "mod_cell          " ,  "cell          ")     
#link.symtab.cell.cell.classinit()
#link.symtab()

import  mod_cell as cell

cell.cell.classinit()
print()

print("tablesize    ",  cell.tablesize())
print("getmovecount ",  cell.getmovecount())
print("markmovecount",  cell.markmovecount())
print("figure       ",  cell.figure(34))
print("topcell      ",  cell.topcell())

print("forw10       ",  cell.forw(10))
print("markmovecount",  cell.markmovecount())
print("back         ",  cell.back())
print("forw         ",  cell.forw())


print('-----------------------')
print("forw9        ",  cell.forw(9))
print("forw19       ",  cell.forw(19))
sys.stdout.flush()
cell.print_pattern(8)
print() 
print("winner       ",  cell.winner())
for i in range(10):
    pass
    #print(cell.spiral(i),end=" ")
print()

print(cell.randomize())
print(cell.randomize(100))
print(cell.randomize(4,5))
print('-----------------------')
sys.stdout.flush()


print("back         ",  cell.back())
print("back         ",  cell.back())
print("back         ",  cell.back())
print("back         ",  cell.back())
print("back         ",  cell.back())



cell.forw(0)
cell.forw(12)
cell.forw(1)
cell.forw(13)
cell.forw(2)
cell.forw(13)


print( cell.getmovecount())
print( cell.turn() )
print( cell.turn() )
print( cell.turn_x() )
print( cell.turn_o() )

print( cell.fieldval(3) )
print( cell.fieldval(15) )


#sys.exit()





cell.back()
cell.back()
cell.back()
cell.back()
cell.back()
cell.back()
cell.back()

print(cell.candidates(10,1))
print(cell.posvalue(10))


