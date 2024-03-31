print(__name__)

#-----------------------------------------------------------------------------------------
def drawing_area(area=None):
    if not area==None:
        drawing_area.area=area
    else:
        area=drawing_area.area
    return area    


#-----------------------------------------------------------------------------------------
def cairo_context(context=None):
    if not context==None:
        cairo_context.context=context
    else:
        context=cairo_context.context
    return context

#-----------------------------------------------------------------------------------------
