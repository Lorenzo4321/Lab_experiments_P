import tkinter as tk
import tkinter.font as tkFont
import os

lang_inst_var = []
name = []
number = []
EEGlab_var = []

class App:
    def __init__(self, LabRecorder_path, Keybord_path):
        # setting title
        self.lang_inst_var = None
        root = tk.Tk()
        root.title("GUI_HBFS")
        self.root = root
        # setting window size
        width = 270
        height = 270
        screenwidth = root.winfo_screenwidth()
        screenheight = root.winfo_screenheight()
        alignstr = '%dx%d+%d+%d' % (width, height, (screenwidth - width) / 2, (screenheight - height) / 2)
        root.geometry(alignstr)
        root.resizable(width=False, height=False)
        # self.lang_inst_var = 0
        self.EEGlab_var = 0
        # self.Keyboard_var = 0
        self.LabRecorder_var = 0
        # self.Ni_var = 0
        self.Quit_var = 0
        self.LabRecorder_path = LabRecorder_path
        self.Keybord_path = Keybord_path

        GLabel_118 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_118["font"] = ft
        GLabel_118["fg"] = "#333333"
        GLabel_118["justify"] = "center"
        GLabel_118["text"] = "Name:"
        GLabel_118.place(x=30, y=40, width=70, height=25)

        GLabel_370 = tk.Label(root)
        ft = tkFont.Font(family='Times', size=14)
        GLabel_370["font"] = ft
        GLabel_370["fg"] = "#333333"
        GLabel_370["justify"] = "center"
        GLabel_370["text"] = "Number:"
        GLabel_370.place(x=40, y=80, width=70, height=25)

        name = tk.StringVar()
        par_name = tk.Entry(root, textvariable=name)
        par_name["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_name["font"] = ft
        par_name["fg"] = "#333333"
        par_name["justify"] = "left"
        par_name["text"] = ""
        par_name.place(x=120, y=40, width=70, height=25)
        self.name = par_name

        num = tk.StringVar
        par_num = tk.Entry(root, textvariable=num)
        par_num["borderwidth"] = "1px"
        ft = tkFont.Font(family='Times', size=10)
        par_num["font"] = ft
        par_num["fg"] = "#333333"
        par_num["justify"] = "left"
        par_num["text"] = ""
        par_num.place(x=120, y=80, width=70, height=25)
        self.num = par_num

        ENG_button = tk.Button(root)
        ENG_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        ENG_button["font"] = ft
        ENG_button["fg"] = "#000000"
        ENG_button["justify"] = "center"
        ENG_button["text"] = "English"
        ENG_button.place(x=20, y=150, width=70, height=25)
        ENG_button["command"] = self.ENG_command

        HEB_button = tk.Button(root)
        HEB_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        HEB_button["font"] = ft
        HEB_button["fg"] = "#000000"
        HEB_button["justify"] = "center"
        HEB_button["text"] = "Hebrew"
        HEB_button.place(x=100, y=150, width=70, height=25)
        HEB_button["command"] = self.HEB_command

        ARB_button = tk.Button(root)
        ARB_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        ARB_button["font"] = ft
        ARB_button["fg"] = "#000000"
        ARB_button["justify"] = "center"
        ARB_button["text"] = "Arabic"
        ARB_button.place(x=180, y=150, width=70, height=25)
        ARB_button["command"] = self.ARB_command

        ok_button = tk.Button(root)
        ok_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        ok_button["font"] = ft
        ok_button["fg"] = "#000000"
        ok_button["justify"] = "center"
        ok_button["text"] = "Ok"
        ok_button.place(x=20, y=200, width=70, height=25)
        ok_button["command"] = self.ok_command

        cancel_button = tk.Button(root)
        cancel_button["bg"] = "#efefef"
        ft = tkFont.Font(family='Times', size=10)
        cancel_button["font"] = ft
        cancel_button["fg"] = "#000000"
        cancel_button["justify"] = "center"
        cancel_button["text"] = "Cancel"
        cancel_button.place(x=180, y=200, width=70, height=25)
        cancel_button["command"] = self.cancel

    def ENG_command(self):
        self.lang_inst_var = 1
        global lang_inst_var
        # return lang_inst_var

    def HEB_command(self):
        self.lang_inst_var = 2
        global lang_inst_var
        # return lang_inst_var

    def ARB_command(self):
        self.lang_inst_var = 3
        global lang_inst_var
        # return lang_inst_var

    def ok_command(self):
        self.num = self.num.get()
        self.name = self.name.get()
        # self.lang_inst_var = self.lang_inst_var.get()
        global name
        global number
        global EEGlab_var
        global lang_inst_var
        name.append(self.name)
        number.append(self.num)
        EEGlab_var.append(self.EEGlab_var)
        self.root.destroy()

    def cancel(self):
        self.Quit_var = 1
        quit()

    def num(self):
        return self.num()

        app.root.mainloop()

        if app.Quit_var == 0:

            # message if LabRecorder not activated
            if app.LabRecorder_var == 0:
                root2 = tk.Tk()
                root2.withdraw()
                result = tk.messagebox.askokcancel(title=None,
                                                   message='LabRecorder not active. \n Do you wish to proceed?', )
                if result is False:
                    quit()
            else:
                s = socket.create_connection(("", 22345))

        else:
            quit()
