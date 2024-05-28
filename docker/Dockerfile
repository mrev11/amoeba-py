FROM alpine:latest

RUN apk add  --no-cache  \
    mc \
    git \ 
    gtk+3.0 \
    ttf-dejavu \
    librsvg \
    python3 py3-gobject3 py3-cairo 

RUN cd /root && \
    (yes | git clone git://comfirm.hu/amoeba-py.git) && \
    cd  /root/amoeba-py && \ 
    wget http://comfirm.hu/pub/mod_cell.so

CMD python /root/amoeba-py/amoeba.py -t 15


