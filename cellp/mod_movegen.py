
from    mod_clscell import  cell
from    mod_pvalue  import  *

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

    if( think==1 ):
        MOVEGEN=cell.movegen_white;
    elif( think==2 ):
        MOVEGEN=cell.movegen_black;
    else:
        MOVEGEN=1000;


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

        if( cell.movecount&1==0 ):
            # fekete lep
            vo=c.fieldval[c.layer].white; # oppo
            vt=c.fieldval[c.layer].black; # turn
        else:     
            # feher lep
            vt=c.fieldval[c.layer].white; # oppo
            vo=c.fieldval[c.layer].black; # turn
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

