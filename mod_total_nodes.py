
import  sys
import  time

import  mod_cell    as cell


#-----------------------------------------------------------------------------------------
def total_nodes(n=None):

    if( n!=None ):
        if( cell.turn_x() ):
            total_nodes.nodes_black+=n
        if( cell.turn_o() ):
            total_nodes.nodes_white+=n
            
    else:
        nodes=total_nodes.nodes_black+total_nodes.nodes_white
        print("TOTAL_NODES="+numstr(nodes), end="  ")
        print("white="+numstr(total_nodes.nodes_white), end="  ")  
        print("black="+numstr(total_nodes.nodes_black), end="  ")  
        
        if( 1<=(sec:=time.process_time()) ):
            print( "time="+timestr(sec), end="  " )
            print( numstr(int(nodes/sec))+"/s" )
        sys.stdout.flush()

total_nodes.nodes_black=0
total_nodes.nodes_white=0


#-----------------------------------------------------------------------------------------
def numstr(num):
    return f'{num:,}'


#-----------------------------------------------------------------------------------------
def timestr(sec):
    sec=int(sec+0.5)
    s=sec%60
    m=(sec-s)//60
    return str(m)+"m"+str(s)+"s"

#-----------------------------------------------------------------------------------------
    