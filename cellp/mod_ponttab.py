print(__name__)

from mod_pvalue import *

#-----------------------------------------------------------------------------------------
def ponttab(x,w):
    index=0xffff & ((w<<8)|x)
    return ponttab.table[index]

ponttab.table=[0]*0x10000


ponttab.egy=[
"    XXXX",
"   XXXX ",
"  XXXX  ",
" XXXX   ",
"XXXX    "]


ponttab.ket2=[
"_XXX_   ",
" _XXX_  ",
"  _XXX_ ",
"   _XXX_",
"XXX__XXX",
" XX_X_XX",
"XX_X_XX ",
"  X_XX_X",
" X_XX_X ",
"X_XX_X  "]


ponttab.ket1=[
"    _XXX",
"    X_XX",
"    XX_X",
"    XXX_",
"   _XXX ",
"   X_XX ",
"   XX_X ",
"   XXX_ ",
"  _XXX  ",
"  X_XX  ",
"  XX_X  ",
"  XXX_  ",
" _XXX   ",
" X_XX   ",
" XX_X   ",
" XXX_   ",
"_XXX    ",
"X_XX    ",
"XX_X    ",
"XXX_    "]


ponttab.harom2=[
"__XX_   ",
"_X_X_   ",
"_XX__   ",
" __XX_  ",
" _X_X_  ",
" _XX__  ",
"  __XX_ ",
"  _X_X_ ",
"  _XX__ ",
"   __XX_",
"   _X_X_",
"   _XX__",
" XX___XX",
"XX___XX ",
"  X__X_X",
"  X_X__X",
" X__X_X ",
" X_X__X ",
"X__X_X  ",
"X_X__X  "]


ponttab.harom1=[
"    __XX",
"    _X_X",
"    _XX_",
"    X__X",
"    X_X_",
"    XX__",
"   __XX ",
"   _X_X ",
"   _XX_ ",
"   X__X ",
"   X_X_ ",
"   XX__ ",
"  __XX  ",
"  _X_X  ",
"  _XX_  ",
"  X__X  ",
"  X_X_  ",
"  XX__  ",
" __XX   ",
" _X_X   ",
" _XX_   ",
" X__X   ",
" X_X_   ",
" XX__   ",
"__XX    ",
"_X_X    ",
"_XX_    ",
"X__X    ",
"X_X_    ",
"XX__    "]


ponttab.negy2=[
"___X_   ",
"__X__   ",
"_X___   ",
" ___X_  ",
" __X__  ",
" _X___  ",
"  ___X_ ",
"  __X__ ",
"  _X___ ",
"   ___X_",
"   __X__",
"   _X___"]


ponttab.negy1=[
"X___    ",
" X___   ",
"  X___  ",
"   X___ ",
"    X___",
"_X__    ",
" _X__   ",
"  _X__  ",
"   _X__ ",
"    _X__",
"__X_    ",
" __X_   ",
"  __X_  ",
"   __X_ ",
"    __X_",
"___X    ",
" ___X   ",
"  ___X  ",
"   ___X ",
"    ___X"]


#-----------------------------------------------------------------------------------------
def ponttab_feltolt(patterns,value):
    for pattern in patterns:

        x=0
        w=0
        for i in range(8):
            x=x<<1
            w=w<<1
            if( pattern[i]=='X' ):
                x=x|1
                w=w|1
            elif( pattern[i]=='_' ):
                x=x|0
                w=w|1

        #           "    __XX"
        # x=00000000 00000011
        # w=00000000 00001111

        w=((~w)&0xff);   # w=00000000 11110000
        w=w|(w<<8);      # w=11110000 11110000

        for i in range(0x10000):
            k=i
            k=k&w;
            k=k|x
            ponttab.table[k]=value;
            

#-----------------------------------------------------------------------------------------
def ponttab_init():
    ponttab_feltolt( ponttab.negy1  , PVALUE_NEGY1 )
    ponttab_feltolt( ponttab.negy2  , PVALUE_NEGY2 )
    ponttab_feltolt( ponttab.harom1 , PVALUE_HAR1  )
    ponttab_feltolt( ponttab.harom2 , PVALUE_HAR2  )
    ponttab_feltolt( ponttab.ket1   , PVALUE_KET1  )
    ponttab_feltolt( ponttab.ket2   , PVALUE_KET2  )
    ponttab_feltolt( ponttab.egy    , PVALUE_EGY   )

    #print("!=================")
    #for i in range(0x10000):
    #    if( ponttab.table[i] ):
    #        print(i, ponttab.table[i])
    #print("!=================")


#-----------------------------------------------------------------------------------------

