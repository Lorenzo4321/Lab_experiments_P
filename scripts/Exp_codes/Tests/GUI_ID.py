import tkinter as tk
import tkinter.font as tkFont
import os


name = []
number = []
Nr_blocks = []
EEGlab_var = []
class App:
    def __init__(self):
        #setting title
        root = tk.Tk()
        root.title("GUI_ID")
        self.root = root
        #setting window size
        width=270
        height=450
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)

        GLabel_118=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_118["font"] = ft
        GLabel_118["fg"] = "#333333"
        GLabel_118["justify"] = "center"
        GLabel_118["text"] = "Name:"
        GLabel_118.place(x=30,y=40,width=70,height=25)

        GLabel_370=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_370["font"] = ft
        GLabel_370["fg"] = "#333333"
        GLabel_370["justify"] = "center"
        GLabel_370["text"] = "Number:"
        GLabel_370.place(x=40,y=80,width=70,height=25)

        GLabel_400=tk.Label(root)
        ft = tkFont.Font(family='Times',size=14)
        GLabel_400["font"] = ft
        GLabel_400["fg"] = "#333333"
        GLabel_400["justify"] = "center"
        GLabel_400["text"] = "Nr_blocks:"
        GLabel_400.place(x=40,y=80,width=70,height=25)

        name = tk.StringVar()
        par_name=tk.Entry(root, textvariable=name)
        par_name["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times',size=10)
        par_name["font"] = ft
        par_name["fg"] = "#333333"
        par_name["justify"] = "left"
        par_name["text"] = ""
        par_name.place(x=120, y=40, width=70, height=25)
        self.name = par_name

        num = tk.StringVar
        par_num=tk.Entry(root, textvariable=num)
        par_num["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_num["font"] = ft
        par_num["fg"] = "#333333"
        par_num["justify"] = "left"
        par_num["text"] = ""
        par_num.place(x=120, y=80, width=70, height=25)
        self.num = par_num

        Nr_blocks = tk.StringVar
        par_Nr_blocks=tk.Entry(root, textvariable=num)
        par_Nr_blocks["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_Nr_blocks["font"] = ft
        par_Nr_blocks["fg"] = "#333333"
        par_Nr_blocks["justify"] = "left"
        par_Nr_blocks["text"] = ""
        par_Nr_blocks.place(x=120, y=120, width=70, height=25)
        self.Nr_blocks = Nr_blocks


        ok_button=tk.Button(root)
        ok_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        ok_button["font"] = ft
        ok_button["fg"] = "#000000"
        ok_button["justify"] = "center"
        ok_button["text"] = "Ok"
        ok_button.place(x=20,y=410,width=70,height=25)
        ok_button["command"] = self.ok_command

        cancel_button=tk.Button(root)
        cancel_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times',size=10)
        cancel_button["font"] = ft
        cancel_button["fg"] = "#000000"
        cancel_button["justify"] = "center"
        cancel_button["text"] = "Cancel"
        cancel_button.place(x=180,y=410,width=70,height=25)
        cancel_button["command"] = self.cancel

    def ok_command(self):
        self.num = self.num.get()
        self.name = self.name.get()
        global name
        global number
        global Nr_blocks
        global EEGlab_var
        name.append(self.name)
        number.append(self.num)
        Nr_blocks.append(self.Nr_blocks)
        self.root.destroy()

    def cancel(self):
        self.Quit_var = 1
        quit()

    # def num(self):
    #     return self.num()


