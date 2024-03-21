




def inspect(o,valflg=False):
    print( o, type(o))
    for a in dir(o):
        try:
            oa=getattr(o,a)
            print( alt(callable(oa),"M","A"), 
                   a.ljust(20), 
                   repr(type(oa)).ljust(48), 
                   alt(valflg,oa,""))
        except:
            pass


