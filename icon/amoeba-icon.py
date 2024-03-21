#!/bin/python

import math
import cairo


def DRAW_BLACK(cr):   
    cr.set_source_rgb(0,0,0)

def DRAW_WHITE(cr):   
    cr.set_source_rgb(1,1,1)

def DRAW_EMPTY(cr):   
    cr.set_source_rgb(0.77,0.66,0.22)


surface=cairo.SVGSurface("amoeba.svg", 100, 100)
cr=cairo.Context(surface)

DRAW_EMPTY(cr)
cr.rectangle(0,0,100,100);
cr.fill();

DRAW_BLACK(cr);
cr.move_to(50,0);
cr.line_to(50,100);
cr.move_to(0,50);
cr.line_to(100,50);
cr.set_line_width(3);
cr.stroke();

cr.new_sub_path();
cr.arc(25,25,16,0,2*math.pi);
cr.new_sub_path();
cr.arc(75,75,16,0,2*math.pi);
cr.fill();

DRAW_WHITE(cr);
cr.arc(75,25,16,0,2*math.pi);
cr.new_sub_path();
cr.arc(25,75,16,0,2*math.pi);
cr.fill();


