print(__name__)


from mod_gtk_proxy      import *

def loadcss(css_provider):

    try:
        css_provider.load_from_path('amoeba.css')
        print("load amoeba.css")
    except Exception as e:
        #print(e)
        css="""

        window {
            background-color: #b8b8b8;
        }

        button {
            color: #000000;
            background: #e0e0e0;
            padding: 10px;
            margin: 5px;
        }
        
        label {
            color: #000000; /*ne szurkitse ki a labeleket*/
            font-size: 18px;
        }

        combobox {
            font-size: 16px;
        }

        """
        css_provider.load_from_data(css)
