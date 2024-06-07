#!/bin/bash

export PYTHONPATH=cell

# if ! test -f ${PYTHONPATH}/mod_cell.so; then
#    (cd ${PYTHONPATH} && m)
# fi



# AMOEBA_CONTINUOUS_PLAY=-1 : magtol nem valaszol
# AMOEBA_CONTINUOUS_PLAY=0  : automatikusan valaszol (default)
# AMOEBA_CONTINUOUS_PLAY=1  : onmaga ellen jatszik (1 partit)
# AMOEBA_CONTINUOUS_PLAY=n  : onmaga ellen jatszik  n darab partit

# export AMOEBA_CONTINUOUS_PLAY=0
# export AMOEBA_POWER_BLACK=5
# export AMOEBA_POWER_WHITE=5

# export AMOEBA_TABLESIZE=16
# export AMOEBA_CELLSIZE=48
# export AMOEBA_COLOR=77,66,22
export AMOEBA_BLINK=1

./amoeba "$@"  | tee  log-amoeba 

