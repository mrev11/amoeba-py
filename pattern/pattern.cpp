
#include <stdio.h>

#define PVALUE_INFIN    9999
#define PVALUE_EGY       100
#define PVALUE_KET2       20
#define PVALUE_KET1       10
#define PVALUE_HAR2        6
#define PVALUE_HAR1        3
#define PVALUE_NEGY2       2
#define PVALUE_NEGY1       1

typedef char XPATTERN[8];


#define TABSIZE 6561
 
static char const *egy[]={
"    XXXX",
"   XXXX ",
"  XXXX  ",
" XXXX   ",
"XXXX    ",
0};

static char const *ket2[]={
"_XXX_   ", 
" _XXX_  ", 
"  _XXX_ ", 
"   _XXX_", 
"XXX__XXX", 
" XX_X_XX", 
"XX_X_XX ", 
"  X_XX_X", 
" X_XX_X ", 
"X_XX_X  ", 
0};


static char const *ket1[]={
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
"XXX_    ",
0};


static char const *harom2[]={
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
"X_X__X  ", 
0};


static char const *harom1[]={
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
"XX__    ",
0};
 

static char const *negy2[]={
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
"   _X___", 
0};


static char const *negy1[]={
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
"    ___X",
0};


//--------------------------------------------------------------------------
static void aprint(XPATTERN a)
{
    int n;
    for(n=0; n<4; n++)
    {
        printf("%c",a[n]);
    }
    printf(".");
    for(n=4; n<8; n++)
    {
        printf("%c",a[n]);
    }
    printf(" ");
}
 
//--------------------------------------------------------------------------
static int str2x(XPATTERN a, char figure)
{
    int x=0;
    
    for(int i=0; i<8; i++)
    {
        x*=3;
        char c=a[i];

        if(  c==' ' )
        {
            //üres
        }
        else if( c==figure ) 
        {
            x+=1; //saját
        }
        else
        {
            x+=2; //foglalt (vagy kilóg)
        }
    }

    return x;
}

//--------------------------------------------------------------------------
static int str2i(char const *x, int base, int len)
{
    int result=0;
    while( len-->0 )
    {
        result*=base;
        result+=*x-'0';
        x++;
    }
    return result;
}
 
//--------------------------------------------------------------------------
static void i2str(int i, char *x, int base, int len) 
{
    while( len-->0 )
    {
        *(x+len)='0'+i%base;
        i/=base;
    }
}

//--------------------------------------------------------------------------
static int table[TABSIZE]; 

//--------------------------------------------------------------------------
static void ponttab_feltolt( char const *XPATTERN[], int ertek )
{
    for(int i=0; i<TABSIZE; i++)
    {
        char x[8]; 
        i2str(i,x,3,8); //nyolcjegyű 3-as számrendszerbeli szám

        for(int n=0; XPATTERN[n]!=0; n++ )
        {
            char xpattern[8];
            for(int j=0; j<8; j++)
            {
                char c=XPATTERN[n][j];
            
                if( c=='X'  )
                {
                    xpattern[j]='1';
                }
                else if( c=='_'  )
                {
                    xpattern[j]='0';
                }
                else
                {
                    xpattern[j]=x[j];
                }
            }
            
            int ix=str2i(xpattern,3,8);
            if( table[ix]==0 )
            {
                table[ix]=ertek;
                break;
            }
        }
    }
}

//--------------------------------------------------------------------------
void ponttab_init()
{
    for(int i=0; i<TABSIZE; i++)
    {
        table[i]=0;
    }
    
    ponttab_feltolt(egy    , PVALUE_EGY);
    ponttab_feltolt(ket2   , PVALUE_KET2);
    ponttab_feltolt(ket1   , PVALUE_KET1);
    ponttab_feltolt(harom2 , PVALUE_HAR2);
    ponttab_feltolt(harom1 , PVALUE_HAR1);
    ponttab_feltolt(negy2  , PVALUE_NEGY2);
    ponttab_feltolt(negy1  , PVALUE_NEGY1);
}


//--------------------------------------------------------------------------
int ponttab(XPATTERN a, char figure)
{
    return table[ str2x(a,figure) ];
}

//--------------------------------------------------------------------------
void ponttab_print(XPATTERN a)
{
    int ix=str2x(a,'X');
    int io=str2x(a,'O');
    printf("%4d(%3d) %4d(%3d)",io,table[io],ix,table[ix]);
    aprint(a);
    printf("\n");
}

 
//--------------------------------------------------------------------------
int main()
{
    ponttab_init();

    printf("pattern_value=[");
    for(int n=0; n<TABSIZE; n++)
    {
        printf("%d,\n",table[n]);
    }
    printf("]\n");

    return 0;
}


//--------------------------------------------------------------------------
