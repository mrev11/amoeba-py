
#include <stdio.h>


static int tabsiz=12;


int tablesize()
{
    //printf("TABLESIZE()->%d\n",tabsiz); fflush(0);
    return tabsiz;
}

int tablesize(int size)
{
    //printf("TABLESIZE(%d)\n",size); fflush(0);
    return tabsiz=size;
}

    