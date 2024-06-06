
#include <PYTHON.h>

#include <cell.h>

#ifdef MINTA
    int cx;
    if( !PyArg_ParseTuple(args, "i", &cx) )
    {
        return NULL;
    }
    PyObject *spiral=PyList_New(size);
    PyObject *item=Py_BuildValue("i",cell::spiral[i]);
    PyList_SetItem(spiral,i,item);
    return spiral;

    return PyLong_FromLong(cx);
    Py_INCREF(Py_True);return Py_True;
    Py_INCREF(Py_False);return Py_False;
    Py_INCREF(Py_None);return Py_None;


//----------------------------------------------------------------------------------------
static PyObject * SAMPLE(PyObject *self, PyObject *args)
{
    Py_INCREF(Py_None); return Py_None;
}

#endif


//----------------------------------------------------------------------------------------
static PyObject * cellidx(PyObject *self, PyObject *args)
{
    int mc;
    if (!PyArg_ParseTuple(args,"i",&mc) )
    {
        return NULL;
    }
    int cx=-1;
    if( 0<=mc && mc <cell::movecount )
    {
        cx=cell::movestack[mc];
    }
    return PyLong_FromLong(cx);
}

//----------------------------------------------------------------------------------------
static PyObject * version(PyObject *self, PyObject *args)
{
    return Py_BuildValue("s","");
}


//----------------------------------------------------------------------------------------
static PyObject * movegen_white(PyObject *self, PyObject *args)
{
    int x;
    if( !PyArg_ParseTuple(args, "i", &x) )
    {
        return NULL;
    }
    cell::movegen_white=x;
    Py_INCREF(Py_None); return Py_None;
}

//----------------------------------------------------------------------------------------
static PyObject * movegen_black(PyObject *self, PyObject *args)
{
    int x;
    if( !PyArg_ParseTuple(args, "i", &x) )
    {
        return NULL;
    }
    cell::movegen_black=x;
    Py_INCREF(Py_None); return Py_None;
}

//----------------------------------------------------------------------------------------
static PyObject * tablesize(PyObject *self, PyObject *args)
{
    extern int tablesize();
    extern int tablesize(int);

    int size=0;
    if( !PyArg_ParseTuple(args, "|i", &size) )
    {
        return NULL;
    }
    if( size>0 )
    {
        size=tablesize(size);
    }
    else
    {
        size=tablesize();
    }
    return PyLong_FromLong(size);
}


//----------------------------------------------------------------------------------------
static PyObject * movestack(PyObject *self, PyObject *args)
{
    int x;
    if (!PyArg_ParseTuple(args,"i",&x) )
    {
        return NULL;
    }
    return PyLong_FromLong(cell::movestack[x]);
}


//----------------------------------------------------------------------------------------
static PyObject * posvalue(PyObject *self, PyObject *args)
{
    int total=0;
    if (!PyArg_ParseTuple(args,"|i",&total) )
    {
        return NULL;
    }
    if( total>0 )
    {
        cell::movegen(total,0);
    }
    return PyLong_FromLong(cell::posvalue());
}


//----------------------------------------------------------------------------------------
static PyObject * candidates(PyObject *self, PyObject *args)
{
    int total,turn;
    if (!PyArg_ParseTuple(args,"ii",&total,&turn) )
    {
        return NULL;
    }

    int cnt=cell::movegen(total,turn);
    PyObject *list=PyList_New(cnt);
    for( int i=0; i<cnt; i++ )
    {
        PyObject *item=Py_BuildValue("i",cell::best[i].cx);
        PyList_SetItem(list,i,item);
    }
    return list;
}


//----------------------------------------------------------------------------------------
static PyObject * turn_o(PyObject *self, PyObject *args)
{
    if( (cell::movecount&1)!=0 )
    {
        Py_INCREF(Py_True);return Py_True;
    }
    else
    {
        Py_INCREF(Py_False);return Py_False;
    }
}

//----------------------------------------------------------------------------------------
static PyObject * turn_x(PyObject *self, PyObject *args)
{
    if( (cell::movecount&1)==0 )
    {
        Py_INCREF(Py_True);return Py_True;
    }
    else
    {
        Py_INCREF(Py_False);return Py_False;
    }
}

//----------------------------------------------------------------------------------------
static PyObject * fieldval(PyObject *self, PyObject *args)
{
    int cx;
    if (!PyArg_ParseTuple(args,"i",&cx) )
    {
        return NULL;
    }
    cell *c=cell::cells[cx];
    int fvw=c->fieldval[c->layer].white;
    int fvb=c->fieldval[c->layer].black;
    return Py_BuildValue("ii",fvw,fvb);
}

//----------------------------------------------------------------------------------------
static PyObject * turn(PyObject *self, PyObject *args)
{
    if( cell::movecount&1 )
    {
        return Py_BuildValue("s","O");
    }
    else
    {
        return Py_BuildValue("s","X");
    }
}

//----------------------------------------------------------------------------------------
static PyObject * restore(PyObject *self, PyObject *args)
{
    cell::restore();
    Py_INCREF(Py_None); return Py_None;
}

//----------------------------------------------------------------------------------------
static PyObject * save(PyObject *self, PyObject *args)
{
    cell::save();
    Py_INCREF(Py_None); return Py_None;
}


//----------------------------------------------------------------------------------------
static PyObject * randomize(PyObject *self, PyObject *args)
{
    int r=-1,c=-1;
    if (!PyArg_ParseTuple(args,"|ii",&r,&c) )
    {
        return NULL;
    }

    if( r<0 && c<0 )
    {
        cell::randomize();
    }
    else if( c<0 )
    {
        cell::randomize(r);
    }
    else
    {
        cell::randomize(r,c);
    }
    Py_INCREF(Py_None); return Py_None;
}

//----------------------------------------------------------------------------------------
static PyObject * spiral(PyObject *self, PyObject *args)
{
    int x,cx=-1;
    if( !PyArg_ParseTuple(args, "i|i", &x,&cx) )
    {
        return NULL;
    }
    if( cx>=0 )
    {
        cell::spiral[x]=cx;
    }
    return PyLong_FromLong(cell::spiral[x]);
}

//----------------------------------------------------------------------------------------
static PyObject * winner(PyObject *self, PyObject *args)
{
    int w=cell::winner;
    if( w=='O' )
        w=1;
    else if( w=='X' )
        w=2;
    else
        w=0;
    return PyLong_FromLong(w);
}


//----------------------------------------------------------------------------------------
static PyObject * print_pattern(PyObject *self, PyObject *args)
{
    int cx;
    if( !PyArg_ParseTuple(args, "i", &cx) )
    {
        return NULL;
    }
    cell::print_pattern(cx);
    Py_INCREF(Py_None);return Py_None;
}


//----------------------------------------------------------------------------------------
static PyObject * markmovecount(PyObject *self, PyObject *args)
{
    cell::moveforw=cell::movecount;
    Py_INCREF(Py_None); return Py_None;
}


//----------------------------------------------------------------------------------------
static PyObject * back(PyObject *self, PyObject *args)
{
    cell *c=cell::unset();
    if(c)
    {
        return PyLong_FromLong( c->count );
    }

    Py_INCREF(Py_None); return Py_None;
}

//----------------------------------------------------------------------------------------
static PyObject * forw(PyObject *self, PyObject *args)
{
    int cx=-1;
    if (!PyArg_ParseTuple(args,"|i",&cx) )
    {
        return NULL;
    }
    //printf("FORW %d\n",cx);

    if( cx<0 )
    {
        if( cell::movecount<cell::moveforw )
        {
            cx=cell::movestack[cell::movecount];
            cell::cells[cx]->set();
            Py_INCREF(Py_True);return Py_True;
        }
    }
    else if( cx<cell::tablesize*cx<cell::tablesize )
    {
        if( cell::cells[cx]->set() )
        {
            Py_INCREF(Py_True);return Py_True;
        }
    }
    Py_INCREF(Py_False);return Py_False;
}


//----------------------------------------------------------------------------------------
static PyObject * topcell(PyObject *self, PyObject *args)
{
    if( cell::movecount>0 )
    {
        int tc=cell::movestack[cell::movecount-1];
        return PyLong_FromLong(tc);
    }

    Py_INCREF(Py_None);
    return Py_None;
}


//----------------------------------------------------------------------------------------
static PyObject * figure(PyObject *self, PyObject *args)
{
    int cx;
    if (!PyArg_ParseTuple(args,"i",&cx) )
    {
        return NULL;
    }

    int fig=cell::cells[cx]->figure;
    if( fig=='O' )
        fig=1;
    else if( fig=='X' )
        fig=2;
    else
        fig=0;

    return PyLong_FromLong(fig);
}


//----------------------------------------------------------------------------------------
static PyObject * getmovecount(PyObject *self, PyObject *args)
{
    return PyLong_FromLong(cell::movecount);
}

//----------------------------------------------------------------------------------------
static PyObject *cell_classinit(PyObject *self, PyObject *args)
{
    cell::classinit();
    Py_INCREF(Py_None);
    return Py_None;
}


//----------------------------------------------------------------------------------------
static PyObject * system(PyObject *self, PyObject *args)
{
    const char *command;
    int sts;

    if (!PyArg_ParseTuple(args, "s", &command))
    {
        return NULL;
    }
    sts = system(command);
    return PyLong_FromLong(sts);
}


//----------------------------------------------------------------------------------------
static PyObject * hopp(PyObject *self, PyObject *args)
{
    printf("HOPP\n");
    Py_INCREF(Py_None);return Py_None;
}


//----------------------------------------------------------------------------------------
//----------------------------------------------------------------------------------------
static PyMethodDef AmoebaMethods[]={
    {"cellidx"          ,cellidx        ,METH_VARARGS, "Cell index from move."         },
    {"version"          ,version        ,METH_VARARGS, "Modue version string."         },
    {"movegen_white"    ,movegen_white  ,METH_VARARGS, "Movegen parameter for white."  },
    {"movegen_black"    ,movegen_black  ,METH_VARARGS, "Movegen parameter for black."  },
    {"tablesize"        ,tablesize      ,METH_VARARGS, "Tablesize."                    },
    {"movestack"        ,movestack      ,METH_VARARGS, "Stack for moves."              },
    {"posvalue"         ,posvalue       ,METH_VARARGS, "Static position  evaluation."  },
    {"candidates"       ,candidates     ,METH_VARARGS, "Find candidate moves."         },
    {"turn_o"           ,turn_o         ,METH_VARARGS, "O to move."                    },
    {"turn_x"           ,turn_x         ,METH_VARARGS, "X to move."                    },
    {"fieldval"         ,fieldval       ,METH_VARARGS, "Pattern value of cell."        },
    {"turn"             ,turn           ,METH_VARARGS, "Player to move."               },
    {"restore"          ,restore        ,METH_VARARGS, "Restore position."             },
    {"save"             ,save           ,METH_VARARGS, "Save position."                },
    {"randomize"        ,randomize      ,METH_VARARGS, "Generates spiral."             },
    {"spiral"           ,spiral         ,METH_VARARGS, "Random order of cells."        },
    {"winner"           ,winner         ,METH_VARARGS, "Winner figure (1/2) or 0."     },
    {"print_pattern"    ,print_pattern  ,METH_VARARGS, "Patterns around a field."      },
    {"markmovecount"    ,markmovecount  ,METH_VARARGS, "Mark last movecount."          },
    {"back"             ,back           ,METH_VARARGS, "Take back the last figure."    },
    {"forw"             ,forw           ,METH_VARARGS, "Put the next figure on board." },
    {"topcell"          ,topcell        ,METH_VARARGS, "Cell index of last figure."    },
    {"figure"           ,figure         ,METH_VARARGS, "Figure in a cell: 0/1/2"       },
    {"getmovecount"     ,getmovecount   ,METH_VARARGS, "Get movecount."                },
    {"cell_classinit"   ,cell_classinit ,METH_VARARGS, "Initialize cell objects."      },
    {"system"           ,system         ,METH_VARARGS, "Execute a shell command."      },
    {"hopp"             ,hopp           ,METH_VARARGS, "Test function."                },
    {0,0,0,0}
};


//----------------------------------------------------------------------------------------
static struct PyModuleDef amoeba_module = {
    PyModuleDef_HEAD_INIT,
    "mod_cell",                 // name of module 
    0,                          // module documentation, may be NULL 
    -1,                         // size of per-interpreter state of the module, or -1

    AmoebaMethods
};


//----------------------------------------------------------------------------------------
PyMODINIT_FUNC PyInit_mod_cell(void)
{
    return PyModule_Create(&amoeba_module);
}


//----------------------------------------------------------------------------------------
