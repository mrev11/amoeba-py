print(__name__)

import  mod_sizes       as size
import  mod_power       as power

from    mod_pvalue      import *
from    mod_pos2rc      import *
from    mod_cell        import cell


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

    for i in range(size.MAXCELLS):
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







