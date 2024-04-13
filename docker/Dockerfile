FROM archlinux:latest

RUN pacman --noconfirm -Syyu && \
    pacman --noconfirm -S mc git gtk3 python python-gobject python-cairo ttf-dejavu && \
    rm /var/cache/pacman/pkg/*

RUN cd /root && \
    yes| git clone git://comfirm.hu/amoeba-py.git

CMD python /root/amoeba-py/amoeba.py -t 13
    