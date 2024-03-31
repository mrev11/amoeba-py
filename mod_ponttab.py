print(__name__)


from mod_pattern_value import pattern_value


def pat2x(pat,fig):
    x=0
    for i in range(8):
        x*=3;
        c=pat[i]
        if( c==0 ):
            pass
        elif( c==fig ):
            x+=1
        else:
            x+=2    
    return x

def ponttab(pattern,fig):
    return pattern_value[ pat2x(pattern,fig) ]


