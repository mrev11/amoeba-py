
from  importlib  import  import_module
from  inspect    import  getmembers
from  inspect    import  getmembers_static


#-----------------------------------------------------------------------------------------
def symtab(modnam=None):


    if( modnam!=None ):
        mod=getattr(symtab,modnam,None)
        if( mod!=None ):
            print( "*",modnam, mod:=getattr(symtab,modnam,None) )
            for symnam in dir(mod):
                if( symnam[0]=='_' ):
                    continue
                print( " ",modnam+"."+symnam, sym:=getattr(mod,symnam,None) )
            print(".")

    else:
        for modnam in dir(symtab):
            if( modnam[0]=="_" ):
                continue

            print( "*",modnam, mod:=getattr(symtab,modnam,None) )
            for symnam in dir(mod):
                if( symnam[0]=='_' ):
                    continue
                print( " ",modnam+"."+symnam, sym:=getattr(mod,symnam,None) )
            print(".")



#-----------------------------------------------------------------------------------------
def load(modnam,alias=None):

    if( alias==None or len(alias.strip())==0 ):
        alias=modnam
    modnam=modnam.strip()
    alias=alias.strip()
    modref=import_module(modnam) # esteleg mar imporalva van mashonnan

    if( load.debug ):
        print("loaded:",modref,"as",alias)

    mod=getattr(symtab,alias,None)
    if( mod==None ):
        cls=type(alias,(object,),{})
        mod=cls()
        setattr(symtab,alias,mod)

    for symnam in dir(modref):
        if( symnam[0]=="_" ):
            continue
        sym=getattr(modref,symnam)
        if( getattr(sym,"__module__",None)!=modnam  ):
            continue
        setattr(mod,symnam,sym)

load.debug=False


#-----------------------------------------------------------------------------------------
