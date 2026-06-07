

### Amoeba 2.3 for PyGTK


Hasonló program, mint a szomszédos Amoeba projekt,
csak ez Pythonban van megírva, és kevesebb optimalizációt tartalmaz.

Linuxon ugyanazt az  osztott könyvtárat (mod_cell.so) használja a cellák
nyilvántartására, mint amit az előbbi említett program, illetve ha a könyvtár
nem áll rendelkezésre (mint Windowson), akkor visszavált tiszta Python
implementációra.

Rendelkezésre áll egy [Podman image](http://comfirm.hu/pub/amoalp.tar.gz),
ami így futtatható:

        podman load -i amoalp.tar.gz

és az image betöltése után

        podman container run -it  --rm \
            --volume="$HOME/.Xauthority:/root/.Xauthority" \
            --env="DISPLAY" \
            --net=host \
        amoalp "$@"

