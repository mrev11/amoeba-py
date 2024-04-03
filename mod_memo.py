print(__name__)

import traceback


#-----------------------------------------------------------------------------------------
def memowrit(fspec,x):
    if( isinstance(x,str) ):
        x=x.encode("UTF-8")

    try:
        mode="wb" # wt=text, wb=binary
        file=open(fspec,mode)  
    except Exception as e:
        print( "open failed",(fspec,mode), e.args); traceback.print_stack()
        return False
 
    try:
        nbyte=file.write(x)
    except Exception as e:
        # print( "write failed", (file), e.args ); traceback.print_stack()
        nbyte=0
    finally:
        file.close()
        #print("closed")
        
    return nbyte==len(x)
    

#-----------------------------------------------------------------------------------------
def memoread(fspec,binopt=False):

    try:
        mode="rb" # wt=text, wb=binary
        file=open(fspec,mode)
    except Exception as e:
        #print( "open failed",(fspec,mode), e.args); traceback.print_stack()
        if( binopt ):
            return b""
        else:
            return ""
    try:
        x=file.read()
    except Exception as e:
        #print( "read failed",(file), e.args); traceback.print_stack()
        if( binopt ):
            return b""
        else:
            return ""
    finally:
        file.close()
        #print("closed")

    if( binopt ):
        pass
    else:
        try:
            x=x.decode("UTF-8",errors='replace')
        except Exception as e:
            print( "decode failed",(file), e.args);  traceback.print_stack()
            x=b""

    return x


#-----------------------------------------------------------------------------------------
